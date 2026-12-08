# Gazebo law-lane videos

The clips use the ogre2 camera in Gazebo Harmonic. Each clip shows a representative case from the corresponding law-lane scene. The recorder adds visual geometry to links that lack it without changing their mass, collisions, or commands. HUD readings come from the physics probe at the camera timestamp. The summary compares the rerun against the checked-in result JSON. The engine comparison for B-220 uses the 1 ms static pose-command trial from each backend.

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
| P0 | [MP4](https://github.com/user-attachments/assets/30989be9-70d0-4700-a603-b2f7e903be76) | Yes, 0.974766 m carried vs 0 m teleport |
| A-212 | [MP4](https://github.com/user-attachments/assets/136a4c4d-3ac5-4785-b1f2-088d7ee6751c) | Yes, 19.620 mm measured, 19.620 mm mg/k |
| A-227 | [MP4](https://github.com/user-attachments/assets/887977af-5a5e-404a-8f76-b3599ec061da) | Yes, 58.860 mm cumulative tip sag |
| A-216 | [MP4](https://github.com/user-attachments/assets/b14305e1-911a-437f-a1ad-8db43bf0c588) | Yes, 31.008 mrad sine RMS, 31.064 mrad ODE reference |
| A-219 | [MP4](https://github.com/user-attachments/assets/80d54113-b47c-4b52-8d47-ac36b7db3e3b) | Yes, 49.05 N inferred, −2.000 m settled |
| A-189 | [MP4](https://github.com/user-attachments/assets/ef63c55e-8cb9-444d-a896-4ca87e3c070b) | Yes, 180.000 N m/rad effective, ratio 1.000 |
| B-215 | [MP4](https://github.com/user-attachments/assets/b4bb4e75-0fa2-407e-9e00-540ae193e568) | Yes, 1.41e−10 m leaf residual, below the 1 µm readback floor |
| B-218 | [MP4](https://github.com/user-attachments/assets/27065d41-1fb9-4277-8a63-364c078d6283) | Yes, 14.2533 m and 2.6849 m payload travel |
| B-220 | [MP4](https://github.com/user-attachments/assets/6767e958-de87-431e-918f-4d6153b7051c) | Yes, 1.21611 m G2, 2.97 µm teleport |
| B-220 engine comparison | [MP4](https://github.com/user-attachments/assets/72ed3838-5d46-46ca-b8c3-1c504f0244a1) | Yes, 2.97 µm DART, 1.18040 m Bullet Featherstone |
| C-221 | [MP4](https://github.com/user-attachments/assets/5495f775-6950-47fd-98f4-e2a456ad6b61) | Yes, fixed give below 1 µm, spring give 9.809 mm, follow ratio 1 |
| C-229 | [MP4](https://github.com/user-attachments/assets/5f404255-85a1-4122-ae29-b52e0c656c42) | Yes, 0.003969 rad peak, follow ratio 1.0000003 |
| D1 | [MP4](https://github.com/user-attachments/assets/65d62290-2441-4e3d-8a19-423f3e40dbdf) | Yes, 0.49049 mm contact back-off, 1.20835 m cube travel |
| D2 | [MP4](https://github.com/user-attachments/assets/755d5ca7-6e83-49b0-933e-beda3a5418e9) | Yes, 4.68750 m payload travel, 0.000114 mm final lag |
| D1-viz | [MP4](https://github.com/user-attachments/assets/58bc1093-2afc-405f-a13e-efdb5728e9a8) | Yes, 13 native px steady contact gap at 10 kN/m |
| #209 | [MP4](https://github.com/user-attachments/assets/7552bf36-6e39-415d-853a-60307ad83898) | Yes, 148 boxes including 4 forklift pieces, 1 camera |
| #94 | [MP4](https://github.com/user-attachments/assets/1a1d382c-36f0-4ed2-a2a1-7723cd0dacd0) | Yes, 4.69109 m, 5.48948e-12 m |
