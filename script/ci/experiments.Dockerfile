FROM osrf/ros:jazzy-desktop-full@sha256:ae7ad3ac243da1dfd8bd402a2fa08e149ffbf7a385013bd8ef798d0800accdc8
RUN apt-get update -o Dir::Etc::sourceparts=- -o Dir::Etc::sourcelist=sources.list.d/ubuntu.sources \
    && apt-get install -y --no-install-recommends ffmpeg libwebsockets19t64 \
    && rm -rf /var/lib/apt/lists/*
ARG LAUNCH_REPO=https://packages.osrfoundation.org/gazebo/ubuntu-stable/pool/main/g/gz-launch7
ADD --checksum=sha256:d42020e16d6f78462d88eb78f0c6cdfeb26f06c7b30f979a7d2e1ee92a798338 ${LAUNCH_REPO}/gz-launch7-cli_7.1.2-1~noble_amd64.deb /tmp/launch-cli.deb
ADD --checksum=sha256:450df2a7c875e8bb386928aea4586a4b3364bab063e43dd9154af4a8ca01f09b ${LAUNCH_REPO}/libgz-launch7_7.1.2-1~noble_amd64.deb /tmp/launch-lib.deb
RUN dpkg-deb -x /tmp/launch-cli.deb / && dpkg-deb -x /tmp/launch-lib.deb / \
    && rm /tmp/launch-*.deb
ENV GZ_CONFIG_PATH=/usr/share/gz
