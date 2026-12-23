#include <gz/sim/Server.hh>

#include <charconv>
#include <cstdint>
#include <string_view>

int main(int argc, char **argv)
{
  if (argc != 3)
    return 2;

  const std::string_view count(argv[1]);
  std::uint64_t steps{};
  const auto end = count.data() + count.size();
  const auto parsed = std::from_chars(count.data(), end, steps);
  if (parsed.ec != std::errc{} || parsed.ptr != end || steps == 0)
    return 2;

  gz::sim::ServerConfig config;
  config.SetSdfFile(argv[2]);
  gz::sim::Server server(config);
  return server.Run(true, steps, false) ? 0 : 1;
}
