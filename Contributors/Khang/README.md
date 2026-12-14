# Navigation material in the team report

Build the repository root `main.tex`. The navigation contribution is integrated into the existing Robot Aplus report alongside modelling, ROS integration and PPO/SAC; no separate document is required to read the analysis.

## Active modules

| File | Role in the shared manuscript |
| --- | --- |
| `navigation_foundations.tex` | Chapter 2: navigation architecture, AMCL/SLAM, footprint and costmap geometry, global planning. |
| `navigation_control.tex` | Chapter 2: feedback motion, Pure Pursuit/RPP, DWA/DWB, MPPI and command execution. |
| `navigation_results.tex` | Chapter 6: measured NavFn results, planner-selection implications and the limits of historical controller summaries. |
| `../Shared/nav2_drl_comparison.tex` | Chapter 6: interpretation of component studies and the prospective common navigation comparison. |

The existing frame, launch, bridge and runtime-interface modules remain in Chapter 4. Chapter 5 specifies the static worlds, matching rules, metrics and controller-selection criteria. The common requirements table and conclusion connect these experiments to the team's research questions.

## Figures and references

The mathematical and conceptual diagrams in `navigation/figures/tikz/` compile in LaTeX and inherit the report font. They show declared teaching geometry or configuration geometry; they are not synthetic benchmark results. Captions identify the subject, followed by the explanation in the text.

The six PDF plots in `navigation/figures/benchmark/` are unchanged copies of the global-planner archive. Original paths and SHA-256 hashes are retained in `navigation/figures/benchmark/provenance.json`.

The paper uses one bibliography entry for project code and benchmark material: [Autonomous-Robot-Aplus](https://github.com/Thai-Khang-CE/Autonomous-Robot-Aplus/tree/khangn/dev/navigation). Academic papers and official ROS/Nav2 sources support the algorithms. Detailed audit files are maintained in the repository for verification rather than printed as per-line source notes in the report.

## Evidence boundaries

- The global-planner archive measures explicit-start `ComputePathToPose` requests on static maps. It does not measure robot arrival or closed-loop collision performance.
- The 28-world test set contains 280 routes after validation overlaps are excluded. The supplied world files match the archived inputs.
- Historical RPP/DWB/MPPI tuning summaries concern older settings, and their raw local trial archives were not available. They motivate further evaluation but do not select the current controller.
- Current configuration inspection uses navigation commit `818ec3e6009e70f818bb26c59a527a43a506121b`. A new frozen benchmark is required for the current profiles.
- Full Nav2 and PPO/SAC comparison requires common tasks and documented information access, command limits, stopping conditions and independent outcome measurement.

See the repository-root `VALIDATION.md` for the current single-report export. Earlier standalone sources and their source-map/validation records are historical drafting and audit material, not the current submission entry point.
