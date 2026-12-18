# Objectives and rubric traceability

All locations below refer to the single team manuscript, `main.tex`. Navigation extends the existing report; it does not define a separate set of submission requirements.

| Objective or review criterion | Manuscript | Assessment at cutoff |
| --- | --- | --- |
| O1 and RQ1. Reproducible numerical task and feasibility | Chapters 3–4 and 6 | Task, reference methods, quantitative outcomes and training-seed variation retained. |
| O2–O3 and RQ2. Learning and configuration selection | Chapters 2 and 4–6 | PPO/SAC derivations, matched trajectories, confirmation results and sample limits retained. |
| O4 and RQ3. Transfer and measured stopping behavior | Chapters 4 and 6; appendices | Bridge-loss replay preserves the initial verifier failure. Six validation outcomes and the static and dynamic policy comparisons are reported separately. |
| O5 and RQ4. Classical baseline and controlled comparison | Chapters 2 and 4–7 | Verified Dijkstra/A* findings inform reference-path generation. Current local controllers and a common held-out comparison still require execution. |
| Design alternatives and selection rationale | Chapter 4 | Original six-dimension discussion retained; classical implementation choices linked to Chapter 2 theory. |
| Phase 2 plan | Chapter 7 | Weeks 16–30 cover calibration, requalification, prospective development and transfer. Proposed leads require team confirmation. |
| Common functional and non-functional requirements | Chapter 3 | Existing F1–F3 and N1–N2 retained; F4, F5 and N3 integrate navigation into the same table. |
| Contribution integration | Chapters 1–7 | Modelling, ROS/navigation, learning, execution and evaluation form one report. The official cover is unchanged. |
| Reproducibility and presentation | References, appendices and repository audit records | One project GitHub reference; academic sources retained. Original empirical plots and native LaTeX diagrams remain distinguishable. |

## Navigation additions to the common requirements

| Requirement | Manuscript evidence | Outstanding work |
| --- | --- | --- |
| F4. Valid global paths and matched planner comparison | Chapter 5 protocol and Chapter 6 results: 280 routes and 8,400 valid requests per planner. | No robot-arrival or dynamic-obstacle conclusion follows from planner timings. |
| F5. Comparable closed-loop controller behavior | Chapter 2 algorithms; Chapter 5 fixed-path protocol, metrics and selection criteria. | Fresh benchmark of the current RPP/DWB/MPPI profiles. Historical summaries cannot qualify them. |
| N3. Reproducible component experiments | Archived maps/routes, original planner plots, source/configuration records and declared tuning exposure. | Retain new raw trial records and identify validation/test separation before selection. |

The report extends `main` revision `fecce8a4dfa08693fcc5818076c28106e5d8a599`. Navigation configuration inspection uses `818ec3e6009e70f818bb26c59a527a43a506121b`. These identifiers are kept here for reproducibility; the manuscript uses a concise project citation.

## Gazebo evaluation, 18 December 2026

The 240 static outcomes come from the first 120 pairs in plan 735eff0114dbc7f366b76e2e11cfab0c3b3408e5a30b5496678b2331ce80ce57. The scope changed after 236 accepted outcomes. The separate dynamic plan 89ec192e3394f4750e88852d813cc1f92c1d7264b8f4a3c91d5cccacb230a65d contains 120 valid entries across 12 layouts. The six earlier demonstration worlds described in the modelling contribution establish patrol motion only. Chapter 6 reports the subsequent closed-loop evaluation.

The engineering archive under ai/evidence/c2_static_dynamic_360_20261218 contains static_analysis.json, dynamic_analysis/aggregate_metrics.json and c4_assessment/episodes.csv. Group the CSV by cohort and scenario, cross-tabulate PPO outcome against SAC outcome and count each pair once to reproduce the plotted counts. The separate archive contains the evidence index. This report repository does not bundle raw traces or checkpoints.
