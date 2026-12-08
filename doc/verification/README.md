# Independent verification

These historical verdicts cover Gazebo physics and its cross-engine comparisons. Each verdict identifies the revisions reviewed. Retained logs redact credentials, email addresses, and local paths.

| Round | Verifier | Date | Items | Verdict summary | Round file |
| --- | --- | --- | --- | --- | --- |
| R2 | Claude | 2026-12-08 | 16 law items, matched runs, visual evidence | Reproduced results with Gazebo deviations in teleport, recipe, readback and visual evidence. | [Verdict](physics_claude.md) |
| R2 | Codex | 2026-12-08 | 16 law items, spec fidelity, matched arithmetic, visuals | Reproduced shared law measurements and identified seven methodology and reporting gaps. | [Verdict](physics_codex.md) |
| R3 | Claude | 2026-12-08 | R2 findings, law replay, matched and visual evidence | Both law suites reproduced bit-for-bit. Remaining issues included Isaac D1-viz and cross-engine event alignment. | [Verdict](reverify_physics_claude.md) |
| R4 | Codex | 2026-12-08 | D1-viz, B-218, A-212, solver health, comparison, laws | Requested checks passed. B-218 had stale prose and mismatched event clock origins. | [Verdict](reverify_r4_physics_codex.md) |
| R5 | Claude | 2026-12-08 | B-218, B-220, law replay, comparison provenance | Requested fixes verified. Fresh B-220 evidence generation and comparison fallback remained open. | [Verdict](reverify_r5_physics_claude.md) |
| R6 | Claude | 2026-12-08 | B-220 artifact generation, comparison failure, frozen peers, CI | All requested fixes verified. DART remained solver-dependent. | [Verdict](reverify_r6_physics_claude.md) |
| R6 | Codex | 2026-12-08 | B-220 replay, missing-artifact errors, report regeneration, unit tests and CI | All checks verified. Fresh runs matched recorded teleport measurements and both main CI runs passed. | [Verdict](reverify_r6_physics_codex.md) |
