# Robot Aplus world archive audit

## Scope and reproducibility

This is an offline audit of the user-supplied `worlds.zip` against `Thai-Khang-CE/Autonomous-Robot-Aplus` source revision `818ec3e` and its archived `Evaluation_GPL` inputs, raw manifests and route metadata. No ROS or Gazebo experiment was run during this audit. Python source: `audit_worlds.py`; full machine-readable results: `worlds_audit.json`.

Archive SHA-256: `d870a536c4b739db6f6616c3ed1290000043234027e7923847920d4645755ee9`.

## Primary findings

| Check | Result | Interpretation |
|---|---|---|
| v3 SDF/map-YAML/PGM versus archived GPL inputs | PASS: all 39 triplets match byte for byte | Uploaded v3 is exactly compatible with the stored benchmark corpus. |
| v3 map and SDF hashes versus `Evaluation_GPL/worlds.csv` | PASS: all 78 hashes | The archive agrees with the corpus manifest. |
| Original map rasterization from SDF collision boxes | PASS: zero differing pixels in every one of 39 maps | The 0.10 m map agrees with its static box geometry at cell centres. This is not a continuous-space clearance proof. |
| Baseline and instrumented raw session manifests | PASS: all 78 manifests say complete and match world/map/SDF/case hashes | Existing archived metadata are internally consistent; no new runtime execution is implied. |
| Routes versus each `cases.yaml` | PASS: all 390 world–route coordinate pairs match | The reported route roster uses the archived start–goal coordinates. |
| Older directory interchangeability | FAIL for original `navigation_scenarios`: seven SDF/PGM pairs differ | Use pinned benchmark inputs; filename alone is insufficient. |
| Controller result verification from this upload | NOT AVAILABLE | The upload contains world assets, not trial outputs; it cannot prove local controller success rates or rankings. |

## Dataset versions and duplicate handling

- `navigation_scenarios`: 39 triplets, 32 unique PGM hashes. 32 SDF and PGM files match the same-named GPL world; all 39 YAML files match.
- `navigation_scenarios_unique_v2`: 39 triplets, 37 unique PGM hashes. All 117 files match GPL inputs.
- `navigation_scenarios_unique_v3`: 39 triplets, 37 unique PGM hashes. All 117 files match GPL inputs. There is one additional SDF, `open_validation_00_physics2ms_candidate.sdf`, without a separate YAML/PGM pair. Its collision geometry is identical to the normal open-validation world, but `max_step_size` is 0.002 s instead of 0.001 s. It is not in the experiment roster.

The normal v2 and v3 triplets are byte-identical. The v3 directory name alone does not denote changed geometry relative to v2.

The effective GPL split is determined by `metrics/routes.csv`, not the nominal `held_out_test` filename:

| Family | Validation worlds/routes | Retained test worlds/routes | Excluded overlap worlds/routes |
|---|---:|---:|---:|
| Open | 3 / 30 | 10 / 100 | 0 / 0 |
| Narrow | 3 / 30 | 10 / 100 | 0 / 0 |
| Indoor | 3 / 30 | 8 / 80 | 2 / 20 |
| Total | 9 / 90 | 28 / 280 | 2 / 20 |

The duplicate pairs are:

1. `indoor_held_out_test_01` = `indoor_validation_01`.
2. `indoor_held_out_test_06` = `indoor_validation_00`.

Both SDF and PGM hashes match within each pair. No identical map remains between validation and the retained test set. The test family sizes are unequal after exclusion; this should be explicit beside family results and aggregate interpretation. There are 39 named worlds but only 37 distinct map–SDF pairs. Different routes on one world are not independent world draws.

## Exact environment geometry

All 39 matched maps:

- Width × height: 100 × 80 cells.
- Resolution: 0.10 m/cell (float32 runtime representation in manifests is approximately 0.10000000149).
- Map origin: (-5.0, -4.0, 0.0).
- Represented rectangle: 10.0 × 8.0 m.
- Pixel values: 0 (occupied) and 254 (free); no unknown cells in the input image.
- Map YAML: trinary, negate=0, occupied_thresh=0.65, free_thresh=0.196.
- Perimeter walls: north/south centred at y=±4.0 m, size 10.2 × 0.2 × 1.0 m; east/west centred at x=±5.0 m, size 0.2 × 8.0 × 1.0 m.
- Inner clear rectangle between perimeter walls: 9.8 × 7.8 m. This is the wall-to-wall interior, not a whole-scene obstacle-free rectangle.
- Floor plane: 12 × 10 m.
- All non-floor collision models are static, with zero roll/pitch/yaw and axis-aligned box geometry; none has a link/collision pose offset.
- Physics maximum step: 0.001 s. `real_time_factor=1` is a configured target, not evidence of achieved real-time speed.

### Open

Each scene contains four boundary wall boxes and one isolated box (`open_obstacle_0`), five collision boxes in total. Across 13 scenes, the obstacle X dimension is 0.258792–0.409456 m, Y dimension 0.259768–0.380285 m, and height 0.5 m. Its position also varies. This family tests sparse-clutter route geometry, not an empty infinite plane. There are 13 unique maps. Input occupied-cell fraction ranges 4.525–4.650%, including walls.

### Narrow

Each scene contains four perimeter walls and four barrier segments, eight boxes in total. Two barriers lie at x=-1.7 m and x=+1.7 m, each 0.18 m thick and 1.0 m high. Each barrier is split into upper and lower segments, leaving a physical opening of exactly 0.90 m. The opening Y positions vary across the 13 maps. These are doorway-like restrictions and forced turns between openings; the map is not uniformly a 0.90 m corridor. There are 13 unique maps. Occupied-cell fraction is 7.950%.

### Indoor

Each scene contains 13 boxes: four perimeter walls; `east_partition_north`, `east_partition_south` and `west_partition`; `desk`, `cabinet`, `column` and `storage_box`; and two further boxes named `crossing_obstacle` and `patrol_obstacle`.

The partitions are 0.15 m thick and 0.9 m high. The east segments are centred at x=1 m, with a 2.0 m opening between them; the west partition at x=-1.5 m is 5.6 m long. Furniture collision sizes include desk 1.2 × 0.7 × 0.7 m, cabinet 0.7 × 1.2 × 0.8 m, column 0.45 × 0.45 × 1.0 m, and storage box 0.6 × 0.6 × 0.5 m. The two named additional obstacles each use a 0.45 × 0.45 × 0.5 m box. Positions of the named additional boxes vary while the room/furniture layout stays fixed. The word “patrol” in their names is not evidence of motion: these benchmark models are static. There are 13 named scenes, 11 unique maps, and 10.750% occupied cells.

## Experimental meaning of these environments

### Global planner evidence

The archived global benchmark runs only the planning stack with the robot spawned at the origin, a fixed `map -> base_footprint` transform, a stationary LiDAR observation and explicit `ComputePathToPose` start poses. The start–goal pairs do not represent a robot being driven along each returned path. Raw manifests record 30 measured runs plus one warm-up per planner per route, three parallel jobs, and complete sessions. The maximum recorded odometry displacement over the 78 manifests is approximately 1.3446e-12 m; this is recorded odometry, not an independent ground-truth measurement.

`stationary.launch.py` has a Gazebo-to-ROS-only bridge and no controller command path. It uses wall-time scan stamps and `use_sim_time=false`. Therefore, the existing GPL results support comparisons of path production, path geometry, timing under the recorded load, and instrumented search work. They do not establish localization accuracy, route-completion success, collision avoidance, moving-obstacle handling or deployment behavior.

### Local controller environment protocol

Current `tools/local_controller/prepare.py` reads the accepted GPL routes and copies the original SDF/YAML/PGM, checking their hashes. For a newly prepared run it:

1. Verifies the original 0.10 m PGM against all static SDF boxes at cell centres.
2. Saves the original YAML as `<world>.source.yaml` and retains the original PGM.
3. Rasterizes the same boxes at 0.025 m/cell, producing a 400 × 320 navigation grid over the same 10 × 8 m rectangle, and uses it for A* and AMCL.
4. Freezes geometry, launch, config and route inputs in `manifest.json`.

An existing result root with a valid manifest returns early and retains its historical files. Thus the present 0.025 m preparation code cannot prove that a past controller campaign used 0.025 m. Historical results require their frozen map/config manifests. Shared A* waypoints within a controller comparison are appropriate for isolating path execution, but must not be claimed identical to the 0.10 m GPL paths without matching path hashes.

The current protocol specifies 27 validation pilot trials (3 worlds × routes 01, 02, 08 × 3 controllers) and a planned 4,200-trial main campaign (280 routes × 5 repeats × 3 controllers). It uses AMCL, stored A* paths and FollowPath without replanning or recovery. These are protocol definitions, not proof that the complete campaigns were executed.

### Newly documented local results lack transferred raw artifacts

`LOCAL_CONTROLLER_TUNING.md` reports V1, partial V2 and exploratory V3 results. However, its linked `Evaluation_LPC_252`, `Evaluation_LPC_V2` and `log/` directories are absent from this source snapshot. Its closing note explicitly says the logs are local. The upload includes no controller result files. These numerical claims can be attributed as documented summaries, but success rates, paired comparisons, exclusion handling, exact map resolution and configuration identity cannot yet be independently reproduced from the supplied artifacts. They should not be promoted to an audited controller winner.

## Other uploaded worlds

The standalone `baseline.sdf` matches its repository counterpart byte for byte. `motion_safety_fixture.sdf` is not present at the corresponding source location. Neither belongs to the GPL corpus.

The standalone uploaded `aplus_indoor_world.sdf` differs from the repository copy: both moving-obstacle joint effort limits change from 4 to 20, and each obstacle-patrol plugin omits the `contact_topic` present in the repository file. It is a different experiment asset, not the static family world. Claims about moving obstacles or physical contact behavior must name the exact world version and provide runtime trajectory/contact evidence.

## Report integration recommendation

Use the existing original three-family path overview as the representative environment illustration. Keep it unmodified and distinguish path plans from executed trajectories. Add the environment table and provenance explanation before result figures. `environment_description.tex` contains report-ready English text. Do not create a synthetic empirical trajectory or infer local performance from map screenshots.

## Evidence locations

- `Evaluation_GPL/README.md`, scope and data sections.
- `Evaluation_GPL/worlds.csv`.
- `Evaluation_GPL/inputs/<family>/<world>/<world>.sdf`, `.pgm`, `.map.yaml`, `cases.yaml`.
- `Evaluation_GPL/raw/{baseline,expanded_nodes}/<world>/manifest.json`.
- `Evaluation_GPL/metrics/routes.csv`.
- `src/robot_aplus_navigation/tools/global_planner/prepare_scenarios.py` (deterministic route selection).
- `src/robot_aplus_navigation/tools/global_planner/stationary.launch.py` (runtime isolation and time convention).
- `src/robot_aplus_navigation/tools/local_controller/prepare.py`, lines 22–52 and 55–125 (map rasterization, freezing and resume behavior).
- `src/robot_aplus_navigation/tools/local_controller/README.md`, protocol and metrics sections.
- `LOCAL_CONTROLLER_TUNING.md`, linked result directories and final reproducibility note.

## Repeating the offline check

Extract the original `worlds.zip` to a separate working directory, and use a navigation checkout pinned to `818ec3e6009e70f818bb26c59a527a43a506121b`. With Python, NumPy, Pillow and PyYAML available:

```bash
python audit_worlds.py --worlds /path/to/extracted/worlds --archive /path/to/worlds.zip --source /path/to/navigation_source --output /path/to/audit_output
```

The output JSON contains per-file hashes, map rasterization checks, duplicate groups, route checks and archived session identities. This is an offline provenance check, not a new physics trial.
