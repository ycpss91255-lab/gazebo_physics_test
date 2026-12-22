FROM osrf/ros:jazzy-desktop-full@sha256:ae7ad3ac243da1dfd8bd402a2fa08e149ffbf7a385013bd8ef798d0800accdc8
RUN apt-get update -o Dir::Etc::sourceparts=- -o Dir::Etc::sourcelist=sources.list.d/ubuntu.sources \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*
