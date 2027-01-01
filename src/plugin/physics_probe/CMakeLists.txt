cmake_minimum_required(VERSION 3.16)
project(physics_probe LANGUAGES CXX)
find_package(gz-sim8 REQUIRED)
find_package(Boost REQUIRED)
add_library(physics_probe SHARED Probe.cc)
target_compile_features(physics_probe PRIVATE cxx_std_17)
target_link_libraries(physics_probe PRIVATE gz-sim8::gz-sim8 Boost::headers)

add_executable(physics_server Server.cc)
target_compile_features(physics_server PRIVATE cxx_std_17)
target_link_libraries(physics_server PRIVATE gz-sim8::gz-sim8)

add_executable(mesh_counts MeshCounts.cc)
target_link_libraries(mesh_counts PRIVATE gz-sim8::gz-sim8)
