#include <algorithm>
#include <chrono>
#include <cmath>
#include <fstream>
#include <functional>
#include <iomanip>
#include <memory>
#include <set>
#include <tuple>
#include <string>
#include <vector>

#include <boost/property_tree/json_parser.hpp>
#include <sdf/Box.hh>
#include <sdf/Mesh.hh>
#include <gz/common/Mesh.hh>
#include <gz/common/SubMesh.hh>
#include <gz/msgs/image.pb.h>
#include <gz/plugin/Register.hh>
#include <gz/transport/Node.hh>
#include <gz/sim/Link.hh>
#include <gz/sim/Model.hh>
#include <gz/sim/System.hh>
#include <gz/sim/Util.hh>
#include <gz/sim/config.hh>
#include <gz/sim/components/Collision.hh>
#include <gz/sim/components/Camera.hh>
#include <gz/sim/components/Geometry.hh>
#include <gz/sim/components/Light.hh>
#include <gz/sim/components/Material.hh>
#include <gz/sim/components/Visual.hh>
#include <gz/sim/components/Pose.hh>
#include <gz/sim/components/ContactSensorData.hh>
#include <gz/sim/components/JointForceCmd.hh>
#include <gz/sim/components/JointPosition.hh>
#include <gz/sim/components/JointVelocity.hh>
#include <gz/sim/components/JointVelocityCmd.hh>
#include <gz/sim/components/LinearVelocityCmd.hh>
#include <gz/sim/components/AngularVelocityCmd.hh>
#include <gz/sim/components/Model.hh>
#include <gz/sim/components/Name.hh>
#include <gz/sim/components/ParentEntity.hh>
#include <gz/sim/components/PoseCmd.hh>
#include <gz/sim/components/RaycastData.hh>
#include <gz/sim/components/Pose.hh>

namespace physics_test {
using boost::property_tree::ptree;
using namespace gz::sim;
namespace c = gz::sim::components;

struct Profile {
  explicit Profile(const ptree &data)
      : offset(data.get<double>("offset")), start(data.get("start", 0.0)),
        duration(data.get("duration", 1e9)), speed(data.get("speed", 0.0)),
        amplitude(data.get("amplitude", 0.0)), omega(data.get("omega", 0.0)),
        step(data.get("step", 0.0)), acceleration(data.get("acceleration", 0.0)), end(data.get("end", 1e9)) {
    period = data.get("period", 0.0);
    if (const auto values = data.get_child_optional("samples"))
      for (const auto &value : *values) samples.push_back(value.second.get_value<double>());
    if (const auto segment = data.get_child_optional("next"))
      next = std::make_unique<Profile>(*segment);
  }

  double At(double time) const {
    if (!samples.empty()) {
      const double index = std::clamp(time / period, 0.0, static_cast<double>(samples.size() - 1));
      const auto lo = static_cast<std::size_t>(index);
      const auto hi = std::min(lo + 1, samples.size() - 1);
      return samples[lo] + (index - lo) * (samples[hi] - samples[lo]);
    }
    if (time >= end) return next ? next->At(time) : offset;
    if (time < start) return offset;
    const double local = time - start;
    const double elapsed = std::min(local, duration);
    return offset + step + speed * elapsed + 0.5 * acceleration * elapsed * elapsed +
           amplitude * std::sin(omega * local);
  }

  double Rate(double time) const {
    if (time >= end) return next ? next->Rate(time) : 0;
    if (time < start) return 0;
    const double local = time - start;
    const double ramp = local < duration ? speed + acceleration * local : 0;
    return ramp + amplitude * omega * std::cos(omega * local);
  }

  double offset, start, duration, speed, amplitude, omega, step, acceleration, end;
  double period;
  std::vector<double> samples;
  std::unique_ptr<Profile> next;
};

struct Joint {
  Entity entity;
  Profile target;
  std::string mode;
  bool feedForward;
  double stiffness, damping, targetVelocity, load, effort, implicitMass, springReference;
  double kp, ki, lag;
  unsigned int substeps;
  unsigned int holdSteps;
  double requested = 0;
  double applied = 0;
  double integral = 0;
};

struct Body {
  Entity model, link, collision;
  std::string mode;
  std::vector<Profile> motion;
  Entity partner;
  double linearDrag;
};

template<class Component, class Data>
void Set(EntityComponentManager &ecm, Entity entity, const Data &value) {
  ecm.SetComponentData<Component>(entity, value);
}

template<class Component>
double Read(const EntityComponentManager &ecm, Entity entity) {
  const auto *component = ecm.Component<Component>(entity);
  return component && !component->Data().empty() ? component->Data()[0] : 0;
}

template<class Component>
void WriteObserved(std::ostream &out, const EntityComponentManager &ecm, Entity entity, bool classify = false) {
  const auto *component = ecm.Component<Component>(entity);
  if (component && !component->Data().empty() && std::isfinite(component->Data()[0])) {
    out << component->Data()[0];
  } else if (classify && component && !component->Data().empty()) {
    out << (std::isnan(component->Data()[0]) ? "\"NaN\"" : "\"Inf\"");
  } else {
    out << "null";
  }
}

class Probe final : public System, public ISystemConfigure,
                    public ISystemPreUpdate, public ISystemPostUpdate {
 public:
  void Configure(const Entity &world, const std::shared_ptr<const sdf::Element> &sdf,
                 EntityComponentManager &, EventManager &) override {
    this->world = world;
    read_json(sdf->Get<std::string>("spec"), spec);
    out.open(spec.get<std::string>("out"));
    out << std::setprecision(17);
    dt = spec.get<double>("dt");
    if (const auto topic = spec.get_optional<std::string>("camera_topic")) {
      const auto directory = spec.get_optional<std::string>("camera_output");
      std::function<void(const gz::msgs::Image &)> subscriber =
          [directory](const gz::msgs::Image &image) {
        if (!directory || !image.has_header() || image.step() != image.width() * 3) return;
        const auto &stamp = image.header().stamp();
        const auto nanos = 1000000000LL * stamp.sec() + stamp.nsec();
        std::ofstream frame(*directory + "/" + std::to_string(nanos) + ".ppm", std::ios::binary);
        frame << "P6\n" << image.width() << ' ' << image.height() << "\n255\n";
        frame.write(image.data().data(), image.data().size());
      };
      camera.Subscribe(*topic, subscriber);
    }
  }

  void Resolve(EntityComponentManager &ecm) {
    auto getModel = [&](const std::string &name) {
      return Model(ecm.EntityByComponents(c::Model(), c::Name(name), c::ParentEntity(world)));
    };
    for (const auto &entry : spec.get_child("joints")) {
      const auto &data = entry.second;
      const auto entity = getModel(data.get<std::string>("model"))
                              .JointByName(ecm, data.get<std::string>("joint"));
      if (entity == kNullEntity) throw std::runtime_error("probe joint not found");
      ecm.CreateComponent(entity, c::JointPosition());
      ecm.CreateComponent(entity, c::JointVelocity());
      joints.push_back({entity, Profile(data.get_child("target")),
                        data.get<std::string>("mode"), data.get("feed_forward", false), data.get("k", 0.0),
                        data.get("d", 0.0), data.get("target_velocity", 0.0),
                        data.get("load", 0.0), data.get("effort", 1e9), data.get("implicit_mass", 0.0),
                        data.get("spring_reference", 0.0), data.get("kp", 0.0),
                        data.get("ki", 0.0), data.get("lag", 0.0), data.get("substeps", 1u),
                        data.get("hold_steps", 1u)});
      if (!joints.back().holdSteps) throw std::runtime_error("zero hold_steps");
    }
    if (const auto raySpecs = spec.get_child_optional("rays")) {
      c::RaycastDataInfo data;
      for (const auto &entry : *raySpecs) {
        const auto &ray = entry.second;
        gz::math::Vector3d start(ray.get<double>("x"), ray.get<double>("y"), ray.get<double>("z"));
        auto end = start;
        end.X(start.X() + ray.get<double>("length"));
        data.rays.push_back({start, end});
      }
      ecm.CreateComponent(world, c::RaycastData(data));
#if GZ_SIM_MINOR_VERSION >= 16
      ecm.CreateComponent(world, c::NeedsRaycast(true));
#endif
      if (!ecm.Component<c::Pose>(world))
        ecm.CreateComponent(world, c::Pose());
      if (!ecm.Component<c::WorldPose>(world))
        ecm.CreateComponent(world, c::WorldPose());
    }
    for (const auto &entry : spec.get_child("bodies")) {
      const auto &data = entry.second;
      auto model = getModel(data.get<std::string>("model"));
      if (const auto nested = data.get_optional<std::string>("nested")) {
        model = Model(ecm.EntityByComponents(c::Model(), c::Name(*nested), c::ParentEntity(model.Entity())));
      }
      const auto link = model.LinkByName(ecm, data.get("link", std::string("body")));
      if (link == kNullEntity) throw std::runtime_error("probe body not found");
      Link(link).EnableVelocityChecks(ecm);
      const auto collision = ecm.EntityByComponents(c::Collision(), c::ParentEntity(link));
      Body body{model.Entity(), link, collision, data.get("mode", std::string()),
                {}, kNullEntity, data.get("linear_drag_N_s_per_m", 0.0)};
      if (const auto motion = data.get_child_optional("motion"))
        for (const auto &axis : *motion) body.motion.emplace_back(axis.second);
      if (const auto partner = data.get_optional<std::string>("partner")) {
        const auto partnerLink = getModel(*partner).LinkByName(ecm, "body");
        body.partner = ecm.EntityByComponents(c::Collision(), c::ParentEntity(partnerLink));
        ecm.CreateComponent(collision, c::ContactSensorData());
      }
      bodies.push_back(std::move(body));
    }
  }

  void PreUpdate(const UpdateInfo &info, EntityComponentManager &ecm) override {
    if (info.paused) return;
    if (!resolved) {
      Resolve(ecm);
      resolved = true;
    }
#if GZ_SIM_MINOR_VERSION >= 16
    if (auto *request = ecm.Component<c::NeedsRaycast>(world))
      request->Data() = true;
#endif
    const double time = dt * info.iterations;
    const double commandTime = dt * (info.iterations - 1);
    for (auto &joint : joints) {
      const double position = Read<c::JointPosition>(ecm, joint.entity);
      if (joint.mode == "observe") continue;
      if (joint.mode == "held_pd") {
        if ((info.iterations - 1) % joint.holdSteps == 0) {
          const double velocity = Read<c::JointVelocity>(ecm, joint.entity);
          joint.requested = joint.stiffness * (joint.target.At(commandTime) - position)
                            - joint.damping * velocity;
        }
        Set<c::JointForceCmd>(ecm, joint.entity, std::vector<double>{joint.requested});
        continue;
      }
      if (joint.mode == "velocity_pi") {
        if (!joint.substeps || joint.lag <= 0) throw std::runtime_error("invalid PI timing");
        if ((info.iterations - 1) % joint.substeps == 0 && commandTime >= joint.target.start) {
          const double period = dt * joint.substeps;
          const double error = joint.targetVelocity - Read<c::JointVelocity>(ecm, joint.entity);
          const double candidate = joint.integral + period * error;
          joint.requested = joint.kp * error + joint.ki * candidate;
          const double limited = std::clamp(joint.requested, -joint.effort, joint.effort);
          if ((joint.requested - limited) * error <= 0) joint.integral = candidate;
          joint.applied += -std::expm1(-period / joint.lag) * (limited - joint.applied);
        }
        Set<c::JointForceCmd>(ecm, joint.entity, std::vector<double>{joint.applied});
      } else if (joint.mode == "implicit_velocity") {
        const double velocity = Read<c::JointVelocity>(ecm, joint.entity);
        const double gain = joint.damping / (1 + dt * joint.damping / joint.implicitMass);
        joint.requested = gain * (joint.target.Rate(commandTime) - velocity);
        const double speed = velocity + dt * joint.requested / joint.implicitMass;
        Set<c::JointVelocityCmd>(ecm, joint.entity, std::vector<double>{speed});
      } else if (joint.mode == "velocity") {
        Set<c::JointVelocityCmd>(ecm, joint.entity, std::vector<double>{joint.target.Rate(commandTime)});
      } else if (joint.mode == "servo") {
        const double speed = (joint.target.At(time) - position) / dt;
        Set<c::JointVelocityCmd>(ecm, joint.entity, std::vector<double>{speed});
      } else {
        const double velocity = Read<c::JointVelocity>(ecm, joint.entity);
        const double targetVelocity = joint.feedForward
          ? joint.target.Rate(commandTime) : joint.targetVelocity;
        joint.requested = joint.stiffness * (joint.target.At(time - dt) - position) +
                          joint.damping * (targetVelocity - velocity) + joint.load;
        if (joint.mode == "impulse") {
          joint.requested = info.iterations == 1 ? joint.load : 0;
        } else if (joint.mode == "spring_target") {
          // The native spring and damper supply all state feedback inside DART.
          joint.requested = joint.stiffness * (joint.target.At(commandTime) - joint.springReference) +
                            joint.damping * targetVelocity + joint.load;
        } else if (joint.implicitMass > 0) {
          joint.requested = (joint.stiffness * (joint.target.At(commandTime) - position - dt * velocity) +
                             joint.damping * (targetVelocity - velocity) + joint.load) /
                            (1 + dt * (joint.damping + dt * joint.stiffness) / joint.implicitMass);
        }
        joint.applied = std::clamp(joint.requested, -joint.effort, joint.effort);
        // DART applies the SDF joint effort limit itself.
        Set<c::JointForceCmd>(ecm, joint.entity, std::vector<double>{joint.requested});
      }
    }
    for (const auto &body : bodies) {
      if (body.linearDrag != 0) {
        const Link link(body.link);
        const auto velocity = link.WorldLinearVelocity(ecm).value_or(gz::math::Vector3d::Zero);
        link.AddWorldWrench(ecm, -body.linearDrag * velocity, gz::math::Vector3d::Zero);
      }
      if (body.mode == "velocity_only") {
        const auto rotation = Link(body.link).WorldPose(ecm).value().Rot();
        const auto &twist = body.motion;
        Set<c::LinearVelocityCmd>(ecm, body.link, rotation.RotateVectorReverse(
            gz::math::Vector3d(twist[0].At(commandTime), twist[1].At(commandTime), 0)));
        Set<c::AngularVelocityCmd>(ecm, body.link, rotation.RotateVectorReverse(
            gz::math::Vector3d(0, 0, twist[2].At(commandTime))));
        continue;
      }
      if (body.motion.empty()) continue;
      const double sample = body.mode == "overwrite" ? time - dt : time;
      const auto &motion = body.motion;
      const gz::math::Pose3d pose(motion[0].At(sample), motion[1].At(sample),
                                 motion[2].At(sample), 0, 0, motion[3].At(sample));
      Set<c::WorldPoseCmd>(ecm, body.model, pose);
      if (body.mode == "overwrite" || body.mode == "nonstatic_teleport") {
        const auto rate = [&](int axis) { return (motion[axis].At(time) - motion[axis].At(sample)) / dt; };
        // Physics converts link-frame commands using the current ECM link rotation.
        // The finite differences above describe velocities in world coordinates.
        const auto rotation = Link(body.link).WorldPose(ecm).value().Rot();
        Set<c::LinearVelocityCmd>(ecm, body.link,
            rotation.RotateVectorReverse(gz::math::Vector3d(rate(0), rate(1), rate(2))));
        Set<c::AngularVelocityCmd>(ecm, body.link,
            rotation.RotateVectorReverse(gz::math::Vector3d(0, 0, rate(3))));
      }
    }
  }

  void PostUpdate(const UpdateInfo &info, const EntityComponentManager &ecm) override {
    if (info.paused) return;
    if (info.iterations == 1) {
      if (const auto path = spec.get_optional<std::string>("inventory")) WriteInventory(ecm, *path);
    }
    if (const auto step = spec.get_optional<unsigned int>("collision_inventory_step");
        step && info.iterations == *step) {
      WriteCollisionInventory(ecm);
    }
    out << '[' << info.iterations << ",[";
    const char *separator = "";
    for (const auto &joint : joints) {
      out << separator << '[';
      if (joint.mode == "held_pd") {
        WriteObserved<c::JointPosition>(out, ecm, joint.entity, true);
        out << ',';
        WriteObserved<c::JointVelocity>(out, ecm, joint.entity, true);
        if (std::isfinite(joint.requested)) out << ',' << joint.requested << ']';
        else out << ",null]";
        separator = ",";
        continue;
      }
      if (joint.mode == "observe" || joint.mode == "velocity_pi") {
        WriteObserved<c::JointPosition>(out, ecm, joint.entity);
        out << ',';
        WriteObserved<c::JointVelocity>(out, ecm, joint.entity);
      } else {
        out << Read<c::JointPosition>(ecm, joint.entity) << ','
            << Read<c::JointVelocity>(ecm, joint.entity);
      }
      out << ',' << joint.requested << ',' << joint.applied << ']';
      separator = ",";
    }
    out << "],[";
    separator = "";
    for (const auto &body : bodies) {
      const Link link(body.link);
      const auto pose = link.WorldPose(ecm).value();
      const auto velocity = link.WorldLinearVelocity(ecm).value_or(gz::math::Vector3d::Zero);
      bool touching = false;
      double normalForce = 0;
      std::vector<std::pair<double, double>> depths;
      if (const auto *contacts = ecm.Component<c::ContactSensorData>(body.collision)) {
        for (const auto &contact : contacts->Data().contact()) {
          if (contact.collision1().id() != body.partner &&
              contact.collision2().id() != body.partner) continue;
          touching = true;
          if (body.mode == "mesh_support")
            for (int i = 0; i < std::min(contact.normal_size(), contact.depth_size()); ++i)
              depths.emplace_back(contact.depth(i), contact.normal(i).z());
          for (int i = 0; i < std::min(contact.normal_size(), contact.wrench_size()); ++i) {
            const auto &normal = contact.normal(i);
            const auto &force = contact.wrench(i).body_1_wrench().force();
            normalForce += std::abs(normal.x() * force.x() + normal.y() * force.y() +
                                    normal.z() * force.z());
          }
        }
      }
      out << separator << '[' << pose.Pos().X() << ',' << pose.Pos().Y() << ',' << pose.Pos().Z()
          << ',' << pose.Rot().W() << ',' << pose.Rot().X() << ',' << pose.Rot().Y()
          << ',' << pose.Rot().Z() << ',' << velocity.Length() << ',' << touching << ',' << velocity.X() << ',' << velocity.Z() << ',' << normalForce;
      if (body.mode == "mesh_support") {
        out << ",[";
        for (size_t i = 0; i < depths.size(); ++i)
          out << (i ? "," : "") << '[' << depths[i].first << ',' << depths[i].second << ']';
        out << ']';
        if (info.iterations == 1) WriteSupportMesh(ecm, body.partner);
      }
      if (body.mode == "velocity_only" || body.mode == "observe_twist") {
        const auto angular = link.WorldAngularVelocity(ecm).value();
        out << ',' << velocity.Y() << ',' << angular.X() << ',' << angular.Y() << ',' << angular.Z();
      }
      out << ']';
      separator = ",";
    }
    out << ']';
    if (const auto rays = ecm.Component<c::RaycastData>(world)) {
      out << ",[";
      separator = "";
      for (const auto &hit : rays->Data().results) {
        out << separator;
        if (std::isfinite(hit.fraction))
          out << hit.point.X();
        else
          out << "null";
        separator = ",";
      }
      out << ']';
    }
    if (spec.get("record_clock", false))
      out << "," << std::chrono::duration<double>(info.simTime).count()
          << "," << std::chrono::duration<double>(info.realTime).count();
    out << "]\n";
    if ((!joints.empty() && joints.front().mode == "held_pd") ||
        spec.get_optional<std::string>("camera_output")) out.flush();
  }

 private:
  void WriteSupportMesh(const EntityComponentManager &ecm, Entity collision) {
    const auto *geometry = ecm.Component<c::Geometry>(collision);
    const auto *shape = geometry ? geometry->Data().MeshShape() : nullptr;
    const auto *mesh = shape ? loadMesh(*shape) : nullptr;
    if (!mesh || mesh->Name().find("_CONVEX_") == std::string::npos)
      throw std::runtime_error("Missing optimized collision mesh");
    const auto transform = worldPose(collision, ecm);
    out << ",[";
    const char *separator = "";
    for (unsigned int j = 0; j < mesh->SubMeshCount(); ++j) {
      const auto part = mesh->SubMeshByIndex(j).lock();
      if (part->IndexCount() % 3) throw std::runtime_error("Expected collision triangles");
      for (unsigned int k = 0; k < part->IndexCount(); k += 3) {
        out << separator << '[';
        for (unsigned int i = 0; i < 3; ++i) {
          const auto vertex = part->Vertex(part->Index(k + i)) * shape->Scale();
          const auto v = transform.Pos() + transform.Rot() * vertex;
          out << (i ? "," : "") << '[' << v.X() << ',' << v.Y() << ',' << v.Z() << ']';
        }
        out << ']';
        separator = ",";
      }
    }
    out << ']';
  }

  void WriteCollisionInventory(const EntityComponentManager &ecm) {
    std::ofstream inventory(spec.get<std::string>("collision_inventory"));
    inventory << '[';
    const char *separator = "";
    ecm.Each<c::Collision, c::Name, c::Geometry, c::ParentEntity>(
      [&](const Entity &, const c::Collision *, const c::Name *name,
          const c::Geometry *geometry, const c::ParentEntity *parent) {
        const auto *link = ecm.Component<c::Name>(parent->Data());
        const auto shape = geometry->Data().ToElement()->GetFirstElement()->GetName();
        inventory << separator << "[" << std::quoted(link->Data()) << ','
                  << std::quoted(name->Data()) << ',' << std::quoted(shape) << ']';
        separator = ",";
        return true;
      });
    inventory << ']';
  }

  void WriteInventory(const EntityComponentManager &ecm, const std::string &path) {
    std::ofstream manifest(path);
    manifest << std::setprecision(17);
    std::size_t cameras = 0;
    std::size_t lights = 0;
    ecm.Each<c::Camera>([&](const Entity &, const c::Camera *) { ++cameras; return true; });
    ecm.Each<c::Light>([&](const Entity &, const c::Light *) { ++lights; return true; });
    std::set<std::tuple<float, float, float, float>> colors;
    ecm.Each<c::Visual, c::Material>(
      [&](const Entity &, const c::Visual *, const c::Material *material) {
        const auto color = material->Data().Diffuse();
        colors.emplace(color.R(), color.G(), color.B(), color.A());
        return true;
      });
    manifest << "{\"cameras\":" << cameras << ",\"lights\":" << lights
             << ",\"materials\":" << colors.size()
             << ",\"boxes\":[";
    const char *separator = "";
    ecm.Each<c::Visual, c::Geometry, c::ParentEntity>(
      [&](const Entity &entity, const c::Visual *, const c::Geometry *geometry,
          const c::ParentEntity *parent) {
        const auto *box = geometry->Data().BoxShape();
        if (!box) return true;
        const auto model = ecm.Component<c::ParentEntity>(parent->Data());
        const auto name = ecm.Component<c::Name>(model->Data())->Data();
        const auto center = gz::sim::worldPose(entity, ecm).Pos();
        const auto size = box->Size();
        manifest << separator << "[\"" << name << "\"," << center.X() << ','
                 << center.Y() << ',' << center.Z() << ',' << size.X() << ','
                 << size.Y() << ',' << size.Z() << ']';
        separator = ",";
        return true;
      });
    manifest << "]}";
  }

  std::vector<Joint> joints;
  std::vector<Body> bodies;
  std::ofstream out;
  double dt = 0;
  gz::transport::Node camera;
  ptree spec;
  Entity world = kNullEntity;
  bool resolved = false;
};
}  // namespace physics_test

GZ_ADD_PLUGIN(physics_test::Probe, gz::sim::System, physics_test::Probe::ISystemConfigure,
              physics_test::Probe::ISystemPreUpdate, physics_test::Probe::ISystemPostUpdate)
