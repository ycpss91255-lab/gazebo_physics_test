# Kinematic middle link under gravity

Both engines lost 0.57225 m of height in 3.5 s with a dynamic root, an SDF
`<kinematic>true</kinematic>` middle link and a dynamic child. The probe
commands the middle link's horizontal velocity each tick with zero vertical
and angular velocity. The observed drop agrees with one gravity step per
command, N g Δt². Both pins stayed attached but the chain barely swung.
The JSON reports `tracks: false` for this topology. A passing regression
check means the measured limitation was reproduced.

Reversing the base hinge makes the original base and child two dynamic
branches of the middle link. A fixed rail connects to the world because
Bullet Featherstone rejected a direct world prismatic joint. The rail's
prismatic joint takes a velocity command of (next target − current joint
position) / Δt. Neither branch receives pose or velocity overrides.
Both engines tracked within 1 µm and 1 µrad with zero observed final
hold drift. This is a single-axis servo approximation. The test cannot
establish a general six-axis kinematic target or immunity to arbitrary
loads. Gazebo's pose publication floor limits the interpretation of
sub-micrometre differences.

![Tracking, hinge response and energy](charts/internal-link.png)

## Reference and checks

[Internal substitution](https://github.com/ycpss91255-lab/isaac/issues/195)
and [root substitution](https://github.com/ycpss91255-lab/isaac/issues/196)
require exact tracking and valid dynamic branches.
[ADR 0008](https://github.com/ycpss91255-lab/isaac_physics_test/blob/bb43a85bc0a900540d59d8c2e39f1869e8986bb9/src/doc/adr/0008-l2-l3-physics-level-vocabulary-and-coexistence-rules.md)
reports about 6e-8 m for standalone hold and a follow ratio of 1 for
jointed base carry. Neither archive measures this internal topology.
Isaac data pending (paused).

The [base carry driver](https://github.com/ycpss91255-lab/isaac_physics_test/blob/bb43a85bc0a900540d59d8c2e39f1869e8986bb9/src/script/exp_l2_base_carries_arm.py)
supplies the 60 Hz discrete prescription. After 60 stationary ticks,
accelerate at 2 or 5 m/s² for 30 ticks, cruise for 30, brake for 30 and
hold for 60. Travel is 1 or 2.5 m. Each side has a 2 kg cube of edge
0.2 m suspended 0.4 m below its pin. The pins sit at x = ±0.21 m in
the middle frame. Passive damping of 1.5 N m s/rad replaces the held
arm drive so each branch can swing and dissipate energy.

Each trace row stores the iteration, joint states and link states from
the probe. Joint order is slide when present, base pin, child pin.
Link order is middle, base, child. The first two joint fields are angle
or displacement and rate. The first seven link fields are world xyz and
quaternion wxyz. The checks use both world poses to reconstruct each
pin and require less than 2 µm separation. All state fields must be finite.

For the rail, compare each angle against the existing linearized
`pendulum_response` with reversed sign for the +Y axis. Allow 0.06 rad
for finite-angle and discrete-step effects at swings up to 0.57 rad.
Use joint rates for relative energy, since Bullet reported zero link
velocities for moving branches. With I about the pin, swing energy is
I ω²/2 + mgL(1 − cos q). Its excess over cumulative drive work
Σ maL Δsin(q) must stay below 1e-5 J. During the final hold each step
may gain less than 1e-8 J and the end energy must be below 5% of the
energy at the stop. These checks concern swing relative to the moving
middle. They exclude translation of the assembly.

## Reproduction

Use the [probe build](REPRODUCE.md) in the pinned rc3 experiment image
with CPU rendering and no display mounts. Supply eight free ROS domains
starting at the chosen nonzero ROS_DOMAIN_ID (73 is skipped), LOCALHOST
discovery and a unique GZ_PARTITION. Each world gets its own partition.
Run inside the container from the repository root. The camera option
needs a new output directory. Plotting also needs Matplotlib.

```bash
export PYTHONPATH=src/script MPLBACKEND=Agg LIBGL_ALWAYS_SOFTWARE=1
python3 src/script/exp_kinematic_internal_link.py --out run.json --frames frames
python3 tools/plot_internal_link.py run.json --frames frames
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames,duration internal-link.mp4
ffmpeg -i internal-link.mp4 -vf mpdecimate=hi=0:lo=0:frac=0 -fps_mode vfr -f null -
```

The encoder checks every raw PPM hash against the [recorded result](../../test/results/kinematic-internal-link.json)
for that run. Each 2.5 s panel sequence uses ticks 61–210, with four
synchronized views. The two accelerations play in order at simulation
speed. Omitting `--frames` runs physics only, as in CI.
