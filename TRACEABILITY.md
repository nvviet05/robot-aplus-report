# Experimental scope and traceability

The English report describes simulations and analyses complete by 19 December 2026. All section numbers refer to the integrated manuscript. No physical trial or end-to-end policy versus Nav2 ranking is claimed.

| Question | Where to look | Evidence and interpretation |
| --- | --- | --- |
| What did each person build? | 1.3–1.6 | Shared interfaces and individual responsibilities for the model, classical navigation and reinforcement learning. |
| What constraints define success? | 3.3–3.7 and 5.7 | Separate arrival rules, motion limits, independent measurement and the requirements matrix. |
| Why these designs? | 2.7–2.8 and 4.4 | Related studies, information available to each controller, design alternatives and trade-offs. |
| Can the model be used to measure motion? | 4 and 6.2 | Geometry and simulated sensing. Physical calibration remains open. |
| What does classical navigation establish? | 5 and 6.3 | Planning on common maps, tracking on supplied paths and separate development results. |
| When do learned methods help? | 6.4–6.6 and A.1 | A common set of 150 tasks, three seeds per algorithm, one evaluation per baseline, paired uncertainty and a separately budgeted configuration study. |
| Does a stop request become a physical stop? | 6.7 and B | Compare target, pose and odometry records. Preserve the live verifier failures and their replay interpretations. The early detector acted first. |
| Does a fixed policy reach its goal? | 6.8–6.10 and A.2 | 120 retrospective static pairs and a separate challenge with 60 moving-obstacle pairs. Layouts are the resampling units. |
| What would justify physical tests? | 7 and B | The proposed 105-day plan links leads, prerequisites and measurable deliverables. The collision findings preclude a deployment recommendation. |

## Public study sources

- [Navigation development and planner study](https://github.com/Thai-Khang-CE/Autonomous-Robot-Aplus/tree/818ec3e6009e70f818bb26c59a527a43a506121b). The six planner plots in the report are preserved from the team's analysis.
- [Tracking study](https://github.com/Thai-Khang-CE/Autonomous-Robot-Aplus/tree/98f34c96de7a1d7c1bd86d90b31b9da198729d24/Evaluation_LPC_Combined). The scored trials CSV has SHA-256 `bdb5ae0afdc5f331c0df8686c2d258253331d30b7ca7d2bed95655fc84de7466`. Match all three controller rows by route. Use 280 routes per controller for success and 276 joint successes for conditional motion comparisons. The 84 initial development route identifiers recur in the larger study.
- [Khang’s controller analysis](https://github.com/nvviet05/robot-aplus-report/tree/b7c1c7bbf404b23fe9ffdf4c9dc64a77c696d229/Contributors/Khang) supplies the controller comparisons. Figure 34 uses the measured success and processor-load panels. Figure 35 uses two route 08 panels from the [archived track image](https://github.com/Thai-Khang-CE/Autonomous-Robot-Aplus/blob/98f34c96de7a1d7c1bd86d90b31b9da198729d24/Evaluation_LPC_Combined/figures/combined840/paths.png), preserved as `recorded_tracks.png`. The original overview and path PDFs remain in Git for provenance and are excluded from the print build. The original path PDF showed rendering artifacts on the wall boundaries.
- For the tighter settled-pose criterion, match MPPI and RPP on all 280 routes. Both met it on 115, MPPI alone on 149, RPP alone on two and neither on 14. The difference in mean absolute heading error between MPPI and DWB rounds to 0.04 degrees when computed before rounding the two means.
- The numerical graphics manifests in `Images/Chapter4/` and `Images/Results/` give the input and output digests. Labeled inputs refer to separately retained analysis data. The six surviving archives support the architecture, while the historical numerical evaluations lack contemporaneous checkpoint digests.

## Paired policy experiments

The research archive under `ai/evidence/c2_static_dynamic_360_20261218` contains the static analysis, dynamic aggregate metrics and `c4_assessment/episodes.csv`. Group that table by cohort and scenario, then count each PPO/SAC outcome pair once. The static scope was reduced after 236 results were available. At assembly 237 results were carried forward and three completed the pairs. The initially proposed 598-run design remains incomplete. The 120 moving-obstacle runs form a different study.

| Identity | Digest (SHA-256) |
| --- | --- |
| Static plan | `735eff0114dbc7f366b76e2e11cfab0c3b3408e5a30b5496678b2331ce80ce57` |
| Static schedule | `d277a8572c5c867dc3eb4b27b53f6df68c3b22f00b0259d56fa2a81094dc67f0` |
| Static manifest | `4bc1a52c80df660b68712850e8b496aa3975565dba7856b13571460f43986607` |
| Static working source | `704a3312a26b8bb04cc45cea3ee25b4c7d9f9aa491accbd53a906f931995df1b` |
| Moving plan | `89ec192e3394f4750e88852d813cc1f92c1d7264b8f4a3c91d5cccacb230a65d` |
| Moving schedule | `811907ce1dd59cdc7cd2b4ba04c9c9bbf1a262ff1a4bd7a96a42b3af78d72bae` |
| Moving manifest | `840008e6098ba2324fe3a64d1c308a704b83fb39ad43b3e2c33e52d84e7defe5` |
| Moving working source | `4fa8ddaa2783c16c22443b6cea6acb4c09c9104555117886c2ee5cc38bcb0033` |
| PPO final model, seed 0 | `0c4f66119aa1ad32b08a89e192f206de455d395fc8a3a02cf201c4cb0ba420b5` |
| SAC final model, seed 0 | `9410c0cdd7c226fa459f6b49dfd46e9e13285abfca66959c0d5b8c0d160a3f54` |

The two plans share the selected weights, command limits, policy timing and eight checked implementation files. Their complete working-source fingerprints differ. Source-tree digests include uncommitted changes and cannot be reconstructed from a Git commit alone. The public manuscript contains neither the raw archive nor checkpoint files. Appendix A distinguishes verifiable aggregates from quantities that need original telemetry.
