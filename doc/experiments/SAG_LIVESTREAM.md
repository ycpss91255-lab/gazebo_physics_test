# Watch A-212 live

Build the Gazebo `stream` stage from the simulator's main branch and the viewer `runtime` stage from the browser viewer repository. Set `SIM_IMAGE` and `VIEWER_IMAGE` to those local image tags. Choose unused ports for `WS_PORT` and `SERVE_PORT`, and set `GZ_PARTITION` to a unique name for this run.

Build the probe and write the world from the physics checkout.

```bash
docker run --rm --entrypoint bash -v "$PWD:/work" -w /work "$SIM_IMAGE" -ec '
  source /opt/ros/jazzy/setup.bash
  cmake -S src/plugin/physics_probe -B build
  cmake --build build --parallel 2
  python3 src/script/exp_sag_livestream.py .demo-artifacts/sag
'
```

Start Gazebo and the viewer in separate terminals.

```bash
docker run --rm --network host -v "$PWD:/work" -w /work   -e "GZ_PARTITION=$GZ_PARTITION" -e "GZ_WS_PORT=$WS_PORT"   -e GZ_SIM_SYSTEM_PLUGIN_PATH=/work/build   -e GZ_WORLD=/work/.demo-artifacts/sag/world.sdf   --entrypoint bash "$SIM_IMAGE" -ec 'source /opt/ros/jazzy/setup.bash; gz-up stream'
```

```bash
docker run --rm --network host -e "SERVE_PORT=$SERVE_PORT"   -e "GZ_WS_PORT=$WS_PORT" "$VIEWER_IMAGE"
```

Open the viewer at `http://localhost:$SERVE_PORT`. The yellow marker shows the commanded upper position. The 10 kg lift moves between two levels every four simulation seconds during the initial two minutes, then holds the upper position. The raw probe samples in `.demo-artifacts/sag/samples` are line-delimited JSON, with iteration number followed by joint readings and body readings. The upper plateau reads 0.28038 m for a 0.300 m command and a 5000 N/m drive. Stop the stream once finished.
