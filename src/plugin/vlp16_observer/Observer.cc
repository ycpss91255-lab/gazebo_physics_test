#include <gz/msgs/image.pb.h>
#include <gz/msgs/laserscan.pb.h>
#include <gz/msgs/world_stats.pb.h>
#include <gz/transport/Node.hh>
#include <openssl/sha.h>

#include <algorithm>
#include <chrono>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <sstream>
#include <string>
#include <thread>

int main(int argc, char **argv)
{
  if (argc < 2 || argc > 3)
    return 2;
  const int count = std::stoi(argv[1]);
  const bool display = argc == 3;
  std::mutex output;
  gz::transport::Node node;
  if (!node.Subscribe("/world/vlp16/stats",
      std::function<void(const gz::msgs::WorldStatistics &)>(
      [&output](const gz::msgs::WorldStatistics &stats)
      {
        if (stats.paused())
          return;
        const auto now = std::chrono::steady_clock::now().time_since_epoch();
        const auto wall = std::chrono::duration_cast<std::chrono::nanoseconds>(now).count();
        long long cpu = -1;
        std::ifstream usage("/sys/fs/cgroup/cpu.stat");
        std::string key;
        long long value;
        while (usage >> key >> value)
        {
          if (key == "usage_usec")
            cpu = value;
        }
        const auto &stamp = stats.sim_time();
        std::lock_guard<std::mutex> lock(output);
        std::cout << "stats " << stamp.sec() * 1000000000LL + stamp.nsec()
                  << ' ' << wall << ' ' << cpu << ' ' << stats.iterations() << std::endl;
      })))
    return 2;
  if (display && !node.Subscribe("/orbit",
      std::function<void(const gz::msgs::Image &)>(
      [&output, argv](const gz::msgs::Image &image)
      {
        const auto &stamp = image.header().stamp();
        const auto ns = stamp.sec() * 1000000000LL + stamp.nsec();
        const auto path = std::string(argv[2]) + "/" + std::to_string(ns);
        std::ofstream(path, std::ios::binary) << image.data();
        std::lock_guard<std::mutex> lock(output);
        std::cout << "camera " << ns << std::endl;
      })))
    return 2;
  for (int index = 0; index < count; ++index)
  {
    if (!node.Subscribe("/vlp16/" + std::to_string(index),
        std::function<void(const gz::msgs::LaserScan &)>(
        [index, display, &output](const gz::msgs::LaserScan &scan)
        {
          const auto &ranges = scan.ranges();
          const auto &stamp = scan.header().stamp();
          const auto valid = [&scan](double range)
          {
            return std::isfinite(range) && range >= scan.range_min() && range <= scan.range_max();
          };
          std::ostringstream line;
          line << "scan " << index << ' ' << stamp.sec() * 1000000000LL + stamp.nsec() << ' ';
          if (std::any_of(ranges.begin(), ranges.end(), valid))
          {
            unsigned char hash[SHA256_DIGEST_LENGTH];
            SHA256(reinterpret_cast<const unsigned char *>(ranges.data()),
                   ranges.size() * sizeof(double), hash);
            for (const auto byte : hash)
              line << std::hex << std::setw(2) << std::setfill('0') << static_cast<unsigned>(byte);
            line << std::dec;
          }
          else
            line << '-';
          line << ' ' << scan.count() << ' ' << scan.vertical_count();
          if (display)
          {
            for (unsigned ring = 0; ring < scan.vertical_count(); ++ring)
            {
              const double elevation = scan.vertical_angle_min() + ring * scan.vertical_angle_step();
              for (unsigned col = 0; col < scan.count(); col += 6)
              {
                const double range = ranges.Get(ring * scan.count() + col);
                if (!valid(range))
                  continue;
                const double yaw = scan.angle_min() + col * scan.angle_step();
                line << ' ' << range * std::cos(elevation) * std::cos(yaw)
                     << ' ' << range * std::cos(elevation) * std::sin(yaw)
                     << ' ' << range * std::sin(elevation);
              }
            }
          }
          std::lock_guard<std::mutex> lock(output);
          std::cout << line.str() << std::endl;
        })))
      return 2;
  }
  std::cout << "ready" << std::endl;
  gz::transport::waitForShutdown();
}
