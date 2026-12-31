# Gazebo rc2 to rc3

The [summary](summary.csv) compares 63 physics recordings from `aa214d6` with local rc3 runs. Each compressed table gives the old and new values for one experiment. Both releases use Sim 8.16.0 and Physics 7.9.0. The image digest in each result identifies the release.

All 801 core law rows agree, including the two N/A entries. All 1,776 Boolean laws and checks agree across the wider set. The maximum absolute change among core observations is 4.40 × 10⁻¹² for Model A settling speed. No threshold changed.

## Sampling effects

Only the three converted Model A runs have integer or inventory changes. The inventory counts individual trace hash keys added or removed from the frequency tables. The integer column counts changes to shared frequencies and distinct trajectory counts. The largest absolute change is eight occurrences of a single trace in the one-arena CLI sample (14 to 6). The largest displacement change at a given trial index is 0.235588 m for the heavy backstop at CLI trial 29. Independent runs can visit different trajectories even in the same image. See [Model A contact ordering](../MODEL_A_LOCAL.md).

| Model A sample | Trials per launcher, blocking / CLI | Distinct blocking traces, rc2 → rc3 | Distinct CLI traces, rc2 → rc3 | Added / removed keys | Integer changes |
|---|---:|---:|---:|---:|---:|
| Default allocator | 40 / 40 | 1 → 1 | 3 → 5 | 4 / 2 | 3 |
| Repository build | 10 / 8 | 2 → 1 | 4 → 3 | 0 / 0 | 2 |
| One arena | 30 / 30 | 14 → 12 | 8 → 11 | 5 / 4 | 14 |

The default and one-arena batches each include ten additional blocking control trials under `expected_engine_differences`. The comparison script uses the primary measurements. The original registration-order intervention required a diagnostic preload. Its controls and original camera manifest retain their rc2 provenance in the one-arena result. The rc3 batches use the unmodified wrapper. Trace counts are frequency tables of each batch's recorded SHA-256 values.

For the [rc3 camera recording](../../../test/results/artifacts/rc3-model-a-ogre2-proof.json), the #88 Ogre2 camera captured the live Model A scene after each physics step in a separate blocking run. The [RGB24 manifest](../../../test/results/artifacts/rc3-model-a-ogre2-source-frame-hashes.json) pairs each pre-encode hash with its step and Gazebo clock reading. The [supplemental pose diagram](../../../test/results/artifacts/rc3-model-a-proof.json) follows one-arena blocking trial 1. The two runs can follow different contact trajectories.

The [first planar run](planar-first.json) passed its 25 mm position bound but missed the rc2 replay comparison. Its first straight movement appeared one simulation step later, adding 8.33 mm. The isolated repeat used for the baseline matched both rc2 traces. Both runs used the Jazzy bridge.

## Scope

D455 and VLP-16 performance reports retain their original measurements. Historical recording proofs and comparison reports remain tied to their original runs. The [reproduction guide](../REPRODUCE.md) describes the image and commands. Converted models remained local under `$ISAAC_TEST_MODELS/tmp/gazebo_physics_test-145`. Isaac data pending (paused) for missing per-step traces.
