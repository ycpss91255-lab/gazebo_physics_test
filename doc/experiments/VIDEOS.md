# Gazebo law-lane videos

The clips use the ogre2 camera in Gazebo Harmonic. Each clip uses a 60 fps presentation clock aligned to simulated time. The recorder selects the nearest camera image and keeps its original telemetry when the physics grid falls between presentation timestamps. Each clip shows a representative case from the corresponding law-lane scene. The recorder adds visual geometry to links that lack it without changing their mass, collisions, or commands. HUD readings come from the physics probe at the camera timestamp. The summary compares the rerun against the checked-in result JSON. The engine comparison for B-220 uses the 1 ms static pose-command trial from each backend.

## Record locally

Use a Gazebo Jazzy `devel` image built from [gazebo main](https://github.com/ycpss91255-lab/gazebo/tree/main) with Pillow, FFmpeg including libx264 and drawtext, ffprobe, and DejaVu Sans available inside the container. Set `PHYSICS_VIDEO_IMAGE` to that image. The commands mount the physics repository and use software OpenGL with headless EGL.

```bash
docker run --rm --label owner=gazebo-physics-video \
  --env LIBGL_ALWAYS_SOFTWARE=1 \
  --volume "$PWD:/work" --workdir /work --entrypoint bash "$PHYSICS_VIDEO_IMAGE" -ec '
    source /opt/ros/jazzy/setup.bash
    cmake -S src/plugin/physics_probe -B build
    cmake --build build --parallel 2
    python3 src/script/record_law_videos.py --out .demo-artifacts/law-videos
  '
```

The bind mount must permit the container user to write the build and output directories. To record a subset, repeat `--item` for each desired case. The output contains an H.264 clip, two review frames and a numeric comparison JSON for each item. The #209 video holds the freshly rendered static acceptance scene. [Experiment reproduction and law references](REPRODUCE.md)

## Results

| Item | Recording | Matches result JSON |
| --- | --- | --- |
| P0 | [MP4](https://github.com/user-attachments/assets/14fb6268-f08b-4a29-920c-e6377d034a16) | Yes, 0.974766 m carried vs 0 m teleport |
| A-212 | [MP4](https://github.com/user-attachments/assets/92d3494e-bc49-423f-a5d5-0801e6c2174e) | Yes, 19.620 mm measured, 19.620 mm mg/k |
| A-227 | [MP4](https://github.com/user-attachments/assets/e92968c9-86f2-4dc3-abae-2aceda9930ee) | Yes, 58.860 mm cumulative tip sag |
| A-216 | [MP4](https://github.com/user-attachments/assets/add7db01-4466-4b43-8a71-6baa73313a76) | Yes, 31.008 mrad sine RMS, 31.064 mrad ODE reference |
| A-219 | [MP4](https://github.com/user-attachments/assets/abc4710a-6ae9-4e04-afac-772af7eed5c3) | Yes, 49.05 N inferred, −2.000 m settled |
| A-189 | [MP4](https://github.com/user-attachments/assets/508694b2-e2b5-4e85-8b7b-8ba2dfd1d4a6) | Yes, 180.000 N m/rad effective, ratio 1.000 |
| B-215 | [MP4](https://github.com/user-attachments/assets/cb85c6d3-369d-421b-9f21-82adafb36f13) | Yes, 1.41e−10 m leaf residual, below the 1 µm readback floor |
| B-218 | [MP4](https://github.com/user-attachments/assets/eee00ce6-9d74-46fb-a096-ff638e531392) | Yes, 14.2533 m and 2.6849 m payload travel |
| B-220 | [MP4](https://github.com/user-attachments/assets/95ec84de-8ac2-4a1e-9fa0-0e945f108140) | Yes, 1.21611 m G2, 2.97 µm teleport |
| B-220 engine comparison | [MP4](https://github.com/user-attachments/assets/0a2a8e12-5155-4517-9c44-627651f562a0) | Yes, 2.97 µm DART, 1.18040 m Bullet Featherstone |
| C-221 | [MP4](https://github.com/user-attachments/assets/59d0991b-afbd-4e97-ab96-619ddf207913) | Yes, fixed give below 1 µm, spring give 9.809 mm, follow ratio 1 |
| C-229 | [MP4](https://github.com/user-attachments/assets/8bbc8753-17bc-4033-9084-f618f9d1253d) | Yes, 0.003969 rad peak, follow ratio 1.0000003 |
| D1 | [MP4](https://github.com/user-attachments/assets/3bd9f97b-d444-48f6-8438-1ad786326516) | Yes, 0.49049 mm contact back-off, 1.20835 m cube travel |
| D2 | [MP4](https://github.com/user-attachments/assets/95c45e07-08c1-4fd4-b465-dbceb3a202ea) | Yes, 4.68750 m payload travel, 0.000114 mm final lag |
| D1-viz | [MP4](https://github.com/user-attachments/assets/4d05a6ee-6317-4782-807b-2d6fc28cbdc6) | Yes, 13 native px steady contact gap at 10 kN/m |
| #209 | [MP4](https://github.com/user-attachments/assets/b0ea7143-f678-420a-adea-2198970d99f3) | Yes, 148 boxes including 4 forklift pieces, 1 camera |
| #94 | [MP4](https://github.com/user-attachments/assets/8de028c8-3df0-4496-813c-a9083bfbd43a) | Yes, 4.69109 m, 5.48948e-12 m |
