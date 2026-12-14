# Controller evidence audit — source revision d3531e8

Audited on 2026-12-14 against `navigation_source` at full commit `d3531e80410877948c0078760130ee3059f519d6`. This audit inspected source and archived files; it did not execute ROS, Gazebo, controller trials, or physical tests.

## Principal finding

**The repository now contains reported controller results and documented tuning rationale, but it does not contain the raw controller experiment archives needed to independently verify those results.** This is different from the global-planner archive, which contains raw data and an offline verifier. The local-controller selection criteria are concrete and implemented. A validated controller winner is not established by the accessible materials.

The branch update from `ddce1b0` to `d3531e8` adds `LOCAL_CONTROLLER_TUNING.md` and changes report/figure language plus a test. It changes no controller YAML or other navigation configuration. `git ls-tree -r --name-only HEAD` contains no `Evaluation_LPC_252/`, `Evaluation_LPC_V2/`, or `log/` entries, and none of these directories exists in the inspected checkout. The links in the new note target those absent archives. The note itself acknowledges that `log/` refers to a local workspace and that tables/configurations should accompany citations (lines 240–244). `.gitignore` excludes `/log/` (line 6).

Missing files do **not** prove that the experiments were never performed or that the author's account is false. They mean this report can identify the numbers as team-reported results, reproduce them with attribution, and discuss their conditional implications; it cannot claim to have independently recomputed the results, checked path/config hashes, verified exclusions, or demonstrated a final ranking.

## A substantive configuration conflict

`LOCAL_CONTROLLER_TUNING.md:14` says the current controller directory contains DWB V2 and RPP V2. This is not supported by the actual committed files:

| Item | Note's V2 description | Committed source at d3531e8 |
|---|---|---|
| RPP heading speed | 0.30 rad/s (`LOCAL_CONTROLLER_TUNING.md:112`) | 0.22 rad/s (`config/controllers/rpp.yaml:8`) |
| RPP controller state | `stateful: true` (`LOCAL_CONTROLLER_TUNING.md:112`) | `stateful: false` (`rpp.yaml:6`) |
| DWB oscillation reset | 0.8 rad (`LOCAL_CONTROLLER_TUNING.md:79–86`) | No `Oscillation.oscillation_reset_angle` override anywhere in the committed controller/launch configuration; `dwb.yaml` ends at line 45 |
| DWB V3 generator | LimitedAccelGenerator with experimental `sim_period` (`LOCAL_CONTROLLER_TUNING.md:150–180`) | No `trajectory_generator_name` or `sim_period` override in committed DWB YAML |

The report must retain the actual committed numbers in its theory-to-configuration mappings. Describe the V2/V3 settings as separate tuning-note configurations until their archived snapshots or runtime dumps are supplied. The known Nav2 reference defaults support the StandardTrajectoryGenerator interpretation; an installed-binary revision is still needed to reproduce the run.

## What the new note reports

### V1 — a separate 252-trial campaign

Source: `LOCAL_CONTROLLER_TUNING.md:120–132`.

The note reports 28 worlds, 84 routes, and 3 controllers. It distinguishes these 252 trials from a 27-trial pilot. Its per-controller mean motion metrics use **each controller's own successful subset**.

| Controller | Reported passes | Reported strict passes | Stuck / timeout | Mean final XY (cm) | Mean yaw (degrees) | Mean tracking RMSE (cm) |
|---|---:|---:|---:|---:|---:|---:|
| DWB | 73/84 (86.90%) | 31/84 | 10 / 1 | 5.18 | 1.08 | 4.88 |
| MPPI | 83/84 (98.81%) | 79/84 | 1 / 0 | 2.50 | 1.26 | 2.75 |
| RPP | 79/84 (94.05%) | 40/84 | 0 / 5 | 4.81 | 1.01 | 4.02 |

Reported total: 235/252 (93.25%); no collisions reported in the note's opening summary. Arithmetic is internally coherent. Raw outcomes, missingness, configurations, route identities, contact logs, and matched successful subsets could not be checked.

**Permitted interpretation:** MPPI is the leading *reported V1 candidate* on completion and the listed XY/path metrics. This motivates independent validation and resource/timing checks. It is not evidence that MPPI universally outperforms the other algorithms. The conditional means cannot be treated as a same-route comparison, and the denominator differs between the three controllers. RPP's lower reported yaw mean likewise is conditional on its own successful subset.

### V2 — partial two-controller comparison

Source: `LOCAL_CONTROLLER_TUNING.md:134–148`.

The note reports 134 of an intended 168 runs: 67 route pairs for DWB and RPP. These comprise all 28 route-01 worlds, all 28 route-02 worlds, and 11 route-08 worlds. The paired V1 comparison is limited to the same 67 routes; MPPI was not retuned.

| Metric | DWB V1 → V2 | RPP V1 → V2 |
|---|---:|---:|
| Passes | 57/67 → 60/67 | 62/67 → 67/67 |
| Strict passes | 24/67 → 23/67 | 32/67 → 27/67 |
| Both-successful pairs for motion means | 55 | 62 |
| Mean completion (s) | 22.65 → 22.41 | 34.62 → 30.35 |
| Mean rotation-in-place time (s) | 5.38 → 5.24 | 12.46 → 8.56 |
| Mean XY (cm) | 5.21 → 5.27 | 4.73 → 5.09 |
| Mean yaw (degrees) | 0.94 → 1.04 | 1.00 → 2.69 |

The note further reports fewer small oscillations but more broad oscillation in DWB V2. These are distinct indicators and can overlap; they must not be added. Completion improvement and final-pose precision therefore trade off. A complete 84-route or three-controller V2 ranking cannot be inferred from this partial run. The observed prefix is not a random replacement for the missing routes.

### V3 — developmental and diagnostic evidence

Sources: `LOCAL_CONTROLLER_TUNING.md:150–238`.

V3A and V3B report 0/3; V3C reports 3/3 followed by 49/50 attempts over 36 distinct routes and 14 repetitions. Two additional diagnostic seeds on one failed route lie outside that 50. V3C-E reports 3/3 on the selected failed route plus 5/5 on additional routes. The note says E was faster on only 1/5 additional routes, although mean time fell, and jerk increased on all five. It reports 26 cycle warnings across eight E runs and one retried AMCL initialization failure before action dispatch.

These are tuning and case-diagnosis results. They are not 50 independent environments, an untouched holdout, or a justified global winner. The same failing route was repeatedly used to select weights, and the note explicitly calls for testing on routes not used to choose the weights. Offline rescoring of recorded candidates does not establish the trajectory of the reconfigured feedback controller. Multi-parameter changes support package-level comparisons, not isolated causal claims for one critic.

## What is verifiable from the benchmark source

All paths below begin `src/robot_aplus_navigation/tools/local_controller/`.

| Question | Verified implementation and source anchors |
|---|---|
| How many scheduled trials? | `prepare.py:98–123` retains 280 test routes plus 9 validation routes. `benchmark.py:21–34` schedules 1 repeat for pilot, 5 for official, and all three modes with rotating order. `report.py:126–132` enforces 27 or 4,200 expected trials. The 252 and 134 campaigns require their own archived roster/scripts; they cannot be reconstructed simply by relabelling the committed 4,200 design. |
| Which environment inputs? | `prepare.py:33–53` checks original 0.1 m maps against static SDF boxes and rasterizes a new 0.025 m map, retaining the original. `prepare.py:56–62` reuses an existing snapshot only after verifying its manifest. Therefore current source does not prove the resolution of an older missing archive. |
| How is global planning controlled? | `probe.py:110–141` obtains one AStar path, serializes XY and quaternion ZW, and reuses it. `metrics.py:120–127` checks AStar mode and path hash. `benchmark.py:188–194` checks stored path hash when resuming. |
| Pose, start and seed control? | `benchmark.py:21–34,81–123` uses common start/goal and deterministic Gazebo seed per route/repeat, isolated worlds, AMCL and profile snapshot. README lines 17–18 expressly warn this seed does not pin AMCL/MPPI internal randomness or executor timing. |
| Time and action acceptance? | `probe.py:215–241` uses FollowPath, deadline `max(30,12L+10)` simulated seconds, and action status/result. It does not invoke a NavigateToPose BT. |
| Physical motion measurement? | `telemetry.py:36–53` records Gazebo model pose; `probe.py:257–275` logs poses/contacts and classifies outcomes. `metrics.py:107–114` separately computes AMCL XY RMSE against time-interpolated truth. |
| Stable final pose? | `probe.py:249–275` observes 1 s after the action and tests endpoint displacement across the final four sample intervals <0.005 m and wrapped yaw change <0.01 rad. It then checks final true XY ≤0.15 m and absolute yaw ≤0.15 rad (goal yaw is zero). This is a defined sampled settling test, not proof of indefinitely stationary motion. |
| Contact? | `prepare.py:78–91` adds 11 physical contact sensors. `telemetry.py:27–33` identifies non-floor contact. `probe.py:266` requires floor contact in the captured batch. Contact and geometric clearance are separate measurements. |
| Tracking? | `metrics.py:18–27,138–167` computes nearest reference-segment distances, ordinary sample RMSE, distance-weighted RMSE, heading RMSE, and travelled/reference length ratio. |
| Clearance? | `metrics.py:30–81,144,170–171` uses rotated unpadded footprint against static axis-aligned SDF boxes, including after-stop samples. It does not use global-path centerline clearance or costmap inflation as body clearance. |
| Smoothness? | `metrics.py:84–91,145–152,176–185` resamples at 20 Hz; obtains actual signed longitudinal/yaw speeds from Gazebo poses; finite differences give acceleration and jerk. Commands are zero-order held separately at each pipeline stage. This metric is sensitive to sampling/interpolation/noise; it is not directly a comfort or hardware stress measurement. |
| Timing/load? | `metrics.py:153–175,186–190` reports controller-server CPU/RSS, real-time factor, command arrival intervals and log warnings. These do not isolate plugin-internal computation time or demonstrate a certified deadline bound. |
| Failures and missingness? | `report.py:31–44,137–183` verifies outcomes and sample gaps and retains recorded failures in counts. `benchmark.py:132–145,197–217` distinguishes incomplete samples and infrastructure attempts; interrupted dispatches require review. Raw attempts and infrastructure.csv are needed to check selection bias. |
| Statistics? | `report.py:195–224` computes paired differences with 5,000 world-clustered bootstrap draws. Continuous outcome comparisons use paired successes; success/contact use all pairs. `report.py:184` suppresses this output while expected trials remain. No confidence interval was independently available for the narrative's 252/134 trials. |

## Decision criteria and the remaining validation

The report should state a decision hierarchy as an explicit engineering proposal, not pretend that the team has already approved numerical weights or a formal acceptance policy:

1. **Data validity:** frozen configurations, model/maps, path hashes, software/hardware versions, complete raw outcomes and attempts. Verify the actual runtime parameters responsible for the claimed V1/V2/V3 changes; the committed `profile.json` selection is limited (`probe.py:187–201`) and does not dump every changed RPP/DWB parameter.
2. **Task reliability and contact:** pass rate and failure categories on all valid attempts; collision incidence. Show family-specific counts and confidence intervals. Zero contacts on a finite static benchmark is not a general safety proof.
3. **Goal precision:** ordinary pass and strict pass share all-trial denominators. Keep estimated Nav2 acceptance separate from Gazebo after-stop pose error. Do not silently substitute one threshold for the other.
4. **Efficiency and tracking:** matched successful trials for time/path error; show distributions and route-level paired changes, not only different-subset means. Report reference/actual path length and near-obstacle clearance alongside completion.
5. **Command quality and feasibility:** physical-motion jerk, oscillations/reversals, stop intervals, interventions, command limits, CPU/RSS, loop misses and RTF. Check prediction/execution mismatch and reverse-motion asymmetry; these profiles are controller-configuration packages, not algorithm-only comparisons.
6. **Generalization and deployment:** freeze the selected candidate before final holdout; verify on unused layouts/routes with repeated seeds. If V1 test results informed V2 selection, the original `test` filename is not proof of an untouched holdout for the later revision. Full NavigateToPose with BT replanning/recovery, dynamic obstacles, altered sensor/localization conditions and real hardware need additional benchmark evidence if corresponding claims are made.

No extra pass-rate/CPU/jerk thresholds should be invented. The existing 0.15/0.15 and strict 0.05/0.08 outcome rules can be stated as documented protocol thresholds. Whether the strict rule or task completion is the primary deployment requirement remains a project acceptance decision.

## Minimum archive request

To independently validate the reported controller numbers, request `Evaluation_LPC_252/`, `Evaluation_LPC_V2/` and the cited `log/` subdirectories, including the frozen `config/`, `inputs/`, manifest, route roster, `paths/`, raw attempts (result/poses/contacts/commands/resources/profiles/logs), generated `metrics/`, partial completion status and original runner/report versions. A compact archive can initially prioritize manifests, configurations, route rosters, metrics and selected raw trials, but full recomputation of all statistics requires all raw samples.

Until that evidence arrives, report the author's tables with a visible status label and leave independent verification and final selection open. Do not replace verified YAML with the note's V2 declaration.

## Author clarification during this revision

The project author confirmed that the reported RPP/DWB/MPPI evaluation campaigns used earlier configurations and that the revised profiles will be benchmarked again. Accordingly, the old counts are retained only as reported historical tuning evidence. Recovering and auditing those archives could validate the historical account; it would not qualify the revised configurations. A new benchmark with frozen current profiles and identifiable development/held-out cases is required for current-controller selection. Recovering old logs is not a prerequisite for collecting that new evidence.

## Resolution after the V2 configuration push

The subsequently inspected commit `818ec3e6009e70f818bb26c59a527a43a506121b` changes the DWB and RPP profiles, the navigation README and a configuration unit test. RPP now declares `stateful: true` and `rotate_to_heading_angular_vel: 0.30`; DWB adds `Oscillation.oscillation_reset_angle: 0.8`. This resolves the specific discrepancy observed at `d3531e8` above. No trajectory-generator override is added, and MPPI and the shared Nav2 parameters are unchanged. The report's active mappings and configuration snapshot use this later commit.

These committed changes do not supply the missing historical raw archives or qualify current-controller performance. The user's planned new benchmark remains necessary. This resolution records source inspection, not execution of the new ROS configuration or the added unit test.
