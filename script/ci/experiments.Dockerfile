FROM ghcr.io/ycpss91255-lab/gazebo-sim:v0.1.0-rc3@sha256:2141c97a6a50c054ae38cdd73dc0445cbd80288840f27332f0e9fa8d47899646
USER root
ADD --chmod=644 --checksum=sha256:bada363088184dcd7df13d13eec419bb8ef11d0ce360528719093bf7d7e98ee5 https://raw.githubusercontent.com/ycpss91255-lab/gazebo/a45291a709881a3a046bfb2dca46040e6a2fa3e1/script/ci/ros/snapshot.asc /etc/apt/keyrings/ros-snapshot.asc
RUN rm /etc/apt/sources.list.d/gazebo-stable.list && \
    echo 'deb [signed-by=/etc/apt/keyrings/ros-snapshot.asc] http://snapshots.ros.org/jazzy/2026-11-16/ubuntu noble main' > /etc/apt/sources.list.d/ros-snapshot.list && \
    apt-get update --error-on=any && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        cmake make libboost-dev ffmpeg python3-pil fonts-dejavu-core mesa-utils xvfb xauth \
        ros-jazzy-ros-gz-bridge ros-jazzy-ros2run ros-jazzy-rclpy ros-jazzy-rmw-fastrtps-cpp && \
    rm -rf /var/lib/apt/lists/*
USER 1000
