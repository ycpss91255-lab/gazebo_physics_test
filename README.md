# Gazebo physics tests

[繁體中文](doc/readme/README.zh-TW.md) · [简体中文](doc/readme/README.zh-CN.md) · [日本語](doc/readme/README.ja.md)

Drive, contact, attachment and visual experiments for Gazebo Harmonic with DART. The Python drivers generate primitive SDF worlds. A gz-sim 8 system plugin drives joints and records state on each physics step.

- [Reproduce the experiments](doc/experiments/REPRODUCE.md)
- [Compare Gazebo, Isaac Sim and MuJoCo](doc/COMPARISON.md)
- [Gazebo recordings](test/results/) and [pinned Isaac recordings](test/isaac_ref/)

The result files record deviations from the physical laws and include engine versions and source revisions. CI verifies the shared law checksum, Python tests, and the probe build.
