# One integrated team manuscript — 2026-12-14

- Made `main.tex` the sole submission and review entry point, extending the existing Viết/team report rather than requiring a separate navigation report.
- Integrated navigation foundations, local-controller derivations and native TikZ figures into Chapter 2, with ROS 2 configuration explained within each topic.
- Brought the verified planner findings and all six unchanged benchmark figures into Chapter 6 before the retained PPO/SAC results; connected their interpretation to the common evaluation.
- Placed the static-world description with the existing experimental environments, and kept benchmark requirements and evidence limits in the methods/results chapters.
- Added navigation to the existing requirement table instead of maintaining a separate NAV requirement system.
- Collapsed own-code citations to one project GitHub entry and removed the duplicate Nav2 paper reference. Kept academic and official implementation references.
- Preserved the institutional cover and names, Viết's quantitative findings, empirical assets and Phase 2 plan. Kept historical controller data distinct from current configuration claims.
- Exported one combined PDF. See `VALIDATION.md` for checks and scope.

# Navigation evidence, V2 mapping and shared integration — 2026-12-14

- Combined report `main` at `fecce8a4` into `khangn/report`, retaining the latest RL statistics and Phase 2 plan.
- Reorganized the navigation contribution around objectives, requirements, design alternatives, explicit benchmark environments, measurement definitions, results and decisions.
- Inspected navigation commit `818ec3e`: current RPP uses stateful final heading and 0.30 rad/s; DWB has a 0.8 rad oscillation-reset angle. Historical results remain distinct from these current mappings.
- Audited uploaded worlds against the existing global-planner archive, including all 39 world/map triplets, 78 manifests, 390 route identities and removal of overlapping validation layouts. No new ROS experiment was run.
- Connected the verified 280-route planner findings to a conditional A* choice; preserved all six original benchmark PDFs byte for byte.
- Added historical controller tables with explicit source, denominator, incomplete-coverage and missing-archive limitations, plus criteria for the new benchmark the current profiles require.
- Added a native TikZ sequence showing successive qualitative robot poses and headings; retained report fonts, short captions and same-topic theory-to-configuration discussion.
- Updated configuration snapshots, compact source citations and the evidence appendices. See `Contributors/Khang/navigation/VALIDATION.md` for the final export checks.

# Khang navigation theory supplement — 2026-12-14

- Added a standalone English academic report covering robot kinematics, TF, ROS 2, AMCL/SLAM, occupancy and costmaps, NavFn Dijkstra/A*, DWB/RPP/MPPI, command shaping and evaluation.
- Grounded declared parameters in source commit `ddce1b0ed8390a645def5406ff3a14fa1de36df5`, with exact file/line citations, a configuration snapshot and a source map.
- Added reproducible mathematical illustrations and clearly distinguished them from archived measurements.
- Expanded the shared English Nav2 background; clarified the independent DWB-default branch versus historical MPPI/RPP integration profiles.
- Built and visually reviewed the 60-page English navigation report and the updated 84-page shared manuscript; added a validation record and engine-aware Latin Modern font setup.
- Verified archived planner report consistency offline. Did not run new ROS/Gazebo motion experiments or assert unobserved controller campaign results.

# R12 to R13

- Replaced the cumulative status appendices with a provenance index, a historical outcome classification, and a compact release timeline and requirement matrix. Retained the three Open validation pilots, 20 Hz qualification, scheduled spin, restrained wheel trial and zero-only evidence under their original configurations.
- Separated the prospective PPO/SAC design from the former common three-method proposal and the independent Nav2 planner and controller studies. Preserved roster, all sensitivity supports, exposure disclosures, Open-first order, runtime and storage assumptions, and stopped-campaign denominators.
- Expanded Design Alternatives and Selection Rationale and the proposed Phase 2 roadmap. Added requirements and objective traceability. Labels separate the recorded selections from retrospective trade-offs and future alternatives.
- Integrated repository-evidenced contributor material and kept missing member confirmations in the handoff. Removed draft footer, unconfirmed council placeholder and unused outline mode while retaining the institutional template elements and named supervisor.
- Reworked the policy network and inference diagrams. Preserved experimental Figures 18–20 and clarified units, thresholds, endpoints and scope in their captions. Moved forensic provenance out of the paper.
- Preserved original outcomes and reused the R12 record rather than rerunning completed experiments. No production, checkpoint, freeze or authorization changes were made for R13.
