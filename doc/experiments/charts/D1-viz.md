# D1-viz · D1 visualization

Frame statistics, steady following lag and visible reference gap.

| Check | Isaac | Gazebo | MuJoCo | Law prediction and tolerance | Verdict |
|---|---|---|---|---|---|
| gap | N/A (Historical Isaac trace has no calibrated pixel edges) | — | — | None · Historical Isaac trace has no calibrated pixel edges | See full comparison |
| frame_checks | N/A (Historical Isaac trace has no full image statistics) | — | — | None · Historical Isaac trace has no full image statistics | See full comparison |
| lag_4 | 4.977927 (Δ -37.78%) ✗ | 8 (Δ -1.998e-12%) ✓ | 8 (Δ -5.995e-13%) ✓ | 8 · rel 0.03 | Engine deviation |
| gap_4 | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ | [10.95048, 14.95048] · inclusive interval | Reported values pass |
| gap_5 | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ | [10.95048, 14.95048] · inclusive interval | Reported values pass |
| gap_6 | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ | [10.95048, 14.95048] · inclusive interval | Reported values pass |
| gap_7 | — | 13 (Δ to band +0) ✓ | 13 (Δ to band +0) ✓ | [10.95048, 14.95048] · inclusive interval | Reported values pass |
| Full law suite | **FAIL** | **PASS** | **PASS** | Per-case tolerances | Committed law verdicts |

[Full comparison and engine revisions](https://github.com/ycpss91255-lab/gazebo_physics_test/blob/dc0ddb8420c28d0de8d334c3082d6931871f184f/doc/COMPARISON.md)

The charts use the committed synchronized physics samples at both stiffness settings.

![D1-viz 10000-error](https://github.com/user-attachments/assets/2ea71964-9766-4d19-8df2-b1b3e817f2c4)

![D1-viz 10000-position](https://github.com/user-attachments/assets/46cbe3cd-13d1-4e55-bae8-40890b2d6156)

![D1-viz 10000-velocity](https://github.com/user-attachments/assets/253dd114-4ff2-47d8-bfa6-b062ba228aa2)

![D1-viz 1000000-error](https://github.com/user-attachments/assets/9dd48b0c-e2d4-47db-9893-fad249d5a3c8)

![D1-viz 1000000-position](https://github.com/user-attachments/assets/e3f2d820-e7bb-49e3-b2fc-bc05f69688c5)

![D1-viz 1000000-velocity](https://github.com/user-attachments/assets/28fba7a1-c4e5-4250-97c6-739a2012c40d)

[Gazebo law-lane recording](https://github.com/user-attachments/assets/58bc1093-2afc-405f-a13e-efdb5728e9a8)
