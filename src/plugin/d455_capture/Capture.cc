#include <gz/msgs/pose.pb.h>
#include <gz/msgs/boolean.pb.h>
#include <gz/msgs/clock.pb.h>
#include <gz/msgs/image.pb.h>
#include <gz/transport/Node.hh>
#include <openssl/sha.h>

#include <chrono>
#include <cmath>
#include <filesystem>
#include <functional>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <sstream>
#include <string>

int main(int argc, char **argv)
{
  if (argc < 2)
    return 2;

  gz::transport::Node node;
  std::mutex output;
  const bool stepped = std::string(argv[1]) == "stepped";
  const bool moving = stepped || std::string(argv[1]) == "record";
  const bool preview = moving || std::string(argv[1]) == "preview";
  if (!node.Subscribe<gz::msgs::Clock>("/world/d455/clock", [&](const auto &message)
      {
        const auto arrival = std::chrono::steady_clock::now().time_since_epoch();
        const auto &stamp = message.sim();
        if (moving)
        {
          gz::msgs::Pose pose;
          pose.set_name("red");
          pose.mutable_position()->set_x(1.1 * std::sin(1.8 * (stamp.sec() + stamp.nsec() * 1e-9)));
          pose.mutable_position()->set_y(-2);
          pose.mutable_position()->set_z(0.5);
          pose.mutable_orientation()->set_w(1);
          std::function<void(const gz::msgs::Boolean &, const bool)> done = [](const auto &, bool) {};
          node.Request("/world/d455/set_pose", pose, done);
        }
        std::lock_guard lock(output);
        std::cout << "clock " << stamp.sec() * 1000000000LL + stamp.nsec();
        if (moving)
          std::cout << " " << std::chrono::duration_cast<std::chrono::nanoseconds>(arrival).count();
        std::cout << std::endl;
      }))
    return 1;

  for (int i = 2; i < argc; ++i)
  {
    const std::string topic = argv[i];
    const bool depth = topic.find("/depth_") != std::string::npos;
    if (!node.Subscribe<gz::msgs::Image>(topic, [&, topic, depth](const auto &message)
        {
          const auto &pixels = message.data();
          const unsigned int height = depth ? 720 : 800;
          const unsigned int step = depth ? 5120 : 3840;
          const auto format = depth ? gz::msgs::R_FLOAT32 : gz::msgs::RGB_INT8;
          if (message.width() != 1280 || message.height() != height ||
              message.step() != step || message.pixel_format_type() != format ||
              pixels.size() != height * step)
          {
            std::lock_guard lock(output);
            std::cout << "invalid " << topic << std::endl;
            return;
          }
          const auto &stamp = message.header().stamp();
          unsigned char digest[SHA256_DIGEST_LENGTH];
          SHA256(reinterpret_cast<const unsigned char *>(pixels.data()), pixels.size(), digest);
          std::ostringstream hash;
          for (const auto byte : digest)
            hash << std::hex << std::setfill('0') << std::setw(2) << static_cast<unsigned int>(byte);

          std::lock_guard lock(output);
          if (preview)
          {
            std::string filename = topic.substr(topic.rfind('/') + 1) + ".frame";
            if (stepped)
              filename += "." + std::to_string(stamp.sec() * 1000000000LL + stamp.nsec());
            std::ofstream file(filename + ".tmp", std::ios::binary);
            file << stamp.sec() * 1000000000LL + stamp.nsec() << " " << hash.str() << "\n" << pixels;
            file.close();
            std::filesystem::rename(filename + ".tmp", filename);
          }
          std::cout << topic << ' ' << stamp.sec() * 1000000000LL + stamp.nsec()
                    << ' ' << hash.str() << std::endl;
        }))
      return 1;
  }
  gz::transport::waitForShutdown();
}
