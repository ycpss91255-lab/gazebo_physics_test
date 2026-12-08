# Gazebo physics tests

Simulator differences · [Isaac Sim](https://github.com/ycpss91255-lab/isaac_physics_test/blob/main/doc/SIM_DIFFERENCES.md) · [Gazebo](doc/SIM_DIFFERENCES.md) · [MuJoCo](https://github.com/ycpss91255-lab/mujoco_physics_test/blob/main/doc/SIM_DIFFERENCES.md)

[繁體中文](doc/readme/README.zh-TW.md) · [简体中文](doc/readme/README.zh-CN.md) · [日本語](doc/readme/README.ja.md)

Drive, contact, attachment and visual experiments for Gazebo Harmonic with DART. The Python drivers generate primitive SDF worlds. A gz-sim 8 system plugin drives joints and records state on each physics step.

- [Reproduce the experiments](doc/experiments/REPRODUCE.md)
- [Compare Gazebo, Isaac Sim and MuJoCo](doc/COMPARISON.md)
- [Gazebo recordings](test/results/) and [pinned Isaac recordings](test/isaac_ref/)

The result files record deviations from the physical laws and include engine versions and source revisions. CI verifies the shared law checksum, Python tests, and the probe build.

For a PR with visual changes, record and attach the D1 demo with `script/ci/record_demo.sh d1`. Set `PHYSICS_VIDEO_IMAGE` as described in the [video guide](doc/experiments/VIDEOS.md#record-locally). The script records a fresh real-time 60 fps clip and writes `.demo-artifacts/demo.mp4`.
