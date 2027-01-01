#include <gz/common/Mesh.hh>
#include <gz/common/MeshManager.hh>
#include <gz/common/SubMesh.hh>
#include <sdf/Collision.hh>
#include <sdf/Geometry.hh>
#include <sdf/Link.hh>
#include <sdf/Mesh.hh>
#include <sdf/Model.hh>
#include <sdf/Root.hh>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <sstream>

int main(int argc, char **argv) {
  std::map<std::string, const gz::common::Mesh *> meshes;
  for (int i = 1; i + 1 < argc; i += 2) {
    const auto mesh = gz::common::MeshManager::Instance()->Load(argv[i + 1]);
    if (!mesh || !mesh->VertexCount() || !mesh->IndexCount()) return 1;
    meshes[argv[i]] = mesh;
    std::cout << mesh->VertexCount() << " " << mesh->IndexCount() << "\n";
  }

  std::ostringstream xml;
  xml << std::cin.rdbuf();
  sdf::Root root;
  if (!root.LoadSdfString(xml.str()).empty() || !root.Model()) return 1;
  std::cout << std::setprecision(17);
  for (uint64_t i = 0; i < root.Model()->LinkCount(); ++i) {
    const auto link = root.Model()->LinkByIndex(i);
    if (link->CollisionCount() != 1) return 1;
    const auto collision = link->CollisionByIndex(0);
    const auto shape = collision->Geom()->MeshShape();
    gz::math::Pose3d pose;
    if (!shape || !collision->SemanticPose().Resolve(pose, "__model__").empty()) return 1;
    const auto mesh = meshes.at(shape->Uri());
    double low = std::numeric_limits<double>::infinity();
    double high = -low;
    for (unsigned j = 0; j < mesh->SubMeshCount(); ++j) {
      const auto part = mesh->SubMeshByIndex(j).lock();
      for (unsigned k = 0; k < part->VertexCount(); ++k) {
        const auto point = part->Vertex(k) * shape->Scale();
        const double z = pose.Pos().Z() + pose.Rot().RotateVector(point).Z();
        low = std::min(low, z);
        high = std::max(high, z);
      }
    }
    std::cout << link->Name() << " " << low << " " << high << "\n";
  }
}
