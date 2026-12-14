# Objectives and rubric traceability

| Objective or review criterion | Manuscript | Assessment at cutoff |
| --- | --- | --- |
| O1 and RQ1. Reproducible numerical navigation task and feasibility | Chapters 3–4 and 6.3 | Task, baselines, quantitative outcomes and seed variation documented. |
| O2–O3 and RQ2. Learning, configuration selection and behavior | Chapters 4–6 | PPO/SAC results, matched trajectories, configuration confirmation and sample limits documented. |
| O4 and RQ3. Transfer and measured safety behavior | Chapters 4 and 6, Appendices B–C | Functional Open pilots, profile-specific controls and restrained powered stop verified. Broader loaded qualification incomplete. |
| O5 and RQ4. Controlled comparison | Chapters 5–7, Appendix C | Prospective 299-case design and denominators documented. No prospective execution or comparative conclusion. |
| Design alternatives and selection rationale (30-point criterion supplied for review) | Section 4.4 | Six dimensions addressed, plus documented selections versus retrospective trade-offs and untested options. |
| Phase 2 plan (10-point criterion supplied for review) | Section 7.6 | Proposed weeks, leads, entry conditions and measurable deliverables. Team validation pending. |
| Functional and non-functional acceptance traceability | Chapter 3 and Appendix C | Requirements mapped to measured evidence and outstanding qualifications. |
| Shared and individual contributions | Chapter 1, contributor subsections in Chapters 3–6, evidence index | Source ownership and shared evaluation scope distinguished. Member confirmations tracked separately. |
| Reproducibility and presentation | Appendices A–C, evidence collection and visual QA | Included files indexed. Full unbundled archives and historical evidence limits identified. |

## Navigation contribution and current evidence

| Requirement | Report location | Evidence and remaining benchmark |
| --- | --- | --- |
| NAV-1. Consistent geometry, frames and estimation | Shared Chapters 2–4; standalone Chapters 1–3 | Source-grounded AMCL/SLAM and geometry. Pose accuracy and freshness require runtime records. |
| NAV-2. Matched global path comparison | Shared Chapters 5–6; standalone Chapter 6 | Verified archive: 280 retained static-world routes, 8,400 valid requests per planner. A* is a conditional computation-efficiency choice, not proof of faster arrival. |
| NAV-3. Independent controller completion and comparison | Shared Chapters 5–6; standalone Chapters 5–6 | Current V2 settings inspected at `818ec3e`. Historical tuning tables remain attributed; current settings require a new frozen benchmark. |
| NAV-4. Trace final commands to measured motion | Shared Chapter 4; standalone Chapter 5 | Command chain is specified. Timing, intervention and stopping claims require execution measurements for that profile. |
| NAV-5. Reproducible inputs and records | Source appendix and navigation audit files | Uploaded worlds match the global archive; duplicate exclusions are verified. Historical controller raw archives are absent. |
| NAV-6. Qualified classical baseline in a shared task | Shared Chapters 5–7; standalone Chapter 6 | Fixed-path qualification, complete Nav2 navigation and a matched Nav2–DRL comparison are separate evaluations. Old-log recovery does not block a new campaign. |

The latest report main integrated here is `fecce8a4dfa08693fcc5818076c28106e5d8a599`. Its RL statistical analysis and proposed Phase 2 plan are retained.
