# Historical integration notes

The entries below describe prior revisions and checks. For the integrated English manuscript use the current [build instructions](README.md) and [study scope](TRACEABILITY.md). Older controller totals and build details refer to the versions named in each entry.

# Typography and theory organization revision

The joint manuscript retains the same original experiment plots and source data. The differential-drive discussion separates forward/inverse kinematics and odometry, the controller settings and structural properties are tabulated, Pure Pursuit has separate aligned equations, and the reset/step figure has top-aligned headings. The observation figure keeps the original geometry, while replacing its annotation panel with native LaTeX and explaining the range and diagonal normalization constants. The cover uses the existing institutional information with a lighter academic layout. Full PDF compilation and visual QA are required for this revision.

---

# Screenshot and typesetting revision — 2026-12-14

The five user-supplied captures (TF tree, Gazebo indoor environment, AMCL, RViz A* navigation, Gazebo LiDAR) have been integrated and rendered in a local 18-page review proof together with the vertical TikZ pipeline, destination-frame superscript/source-frame subscript notation, displayed wheel kinematics, and parameter-per-row controller table.

**Capture upload status:** all five PNG assets are committed at `Contributors/Khang/figures/captures/`. Their Git blob SHA-1 values were checked against the supplied local image archive. The current source includes these assets automatically; no manual extraction is required. The full repository checkout and full `main.tex` build with the supplied PNGs remain to be verified. The earlier 106-page PDF is not the current integrated PDF.

Screenshots illustrate software operation and the supplied scene; they are not controller benchmark records. No new V2 performance result is claimed.

---

# Integration revision status — 2026-12-14

**Source revision after the 106-page export.** Chapter 2 has deeper TF, localization/SLAM, occupancy/costmap and controller explanations plus a TikZ Nav2 dataflow. Chapter 4 has a new, detailed classical-integration subsection and interface/configuration tables. Chapter 3 motion constraints have been rewritten as a compact table with a protected heading/page break. All modifications target the existing single team manuscript `main.tex`; Viết's PPO/SAC findings remain in their original modules.

**Evidence status.** The added theory is sourced from the project GitHub and named academic/official references. It does not add Gazebo trials. The existing Dijkstra/A* comparison is still the supported planner evidence; local-controller V2 performance and a common Nav2–DRL benchmark remain unverified. Real screenshots are requested in `Contributors/Khang/GAZEBO_CAPTURE_GUIDE.md`.

**Validation already performed.** The five added LaTeX modules were compiled together in a standalone 12-page proof using pdfLaTeX, twice, with no overfull boxes and references resolving in that proof. Their new TikZ flow figure and tables were visually reviewed. The earlier 106-page team PDF predates this source revision; **full-project `main.tex` compilation and visual validation, plus placement of real Gazebo screenshots, are still pending**. Do not describe that older export as the compiled output of the current source.

---

# Integrated team report validation — 2026-12-14

## Deliverable

- Entry point: `main.tex`.
- Output: one English team report, **106 pages**, including the existing cover and appendices.
- PDF exported as `Robot_Aplus_Shared_Report_Updated.pdf`.
- Local build SHA-256 before external storage metadata: `731bafc8118cd4547ac428520d7ade75c18014ffe94ad373df3bf2986c93c2a1`.
- Main report baseline: `fecce8a4dfa08693fcc5818076c28106e5d8a599`.
- Inspected navigation implementation: `818ec3e6009e70f818bb26c59a527a43a506121b`.

The older standalone navigation manuscript is historical drafting material. It is not the current submission or a required companion to this PDF.

## Integration checks

- The existing seven-chapter team report remains the organizing structure.
- Navigation foundations and controller explanations are integrated into Chapter 2. Theory and equations precede the ROS 2 realization within each topic.
- Implementation, environments, evaluation criteria and measured results appear in Chapters 4–6 alongside the retained learning work.
- The common requirements table includes navigation as F4, F5 and N3. There is no separate NAV requirement table in the active report.
- The implementation-profile distinction is explicit: the controller-development command chain and supervised point-goal chain are not represented as the same qualified runtime.
- Own-code sources use one project GitHub bibliography entry. Academic/official references remain. No per-file/line source appendix is required to read the active navigation text.

## Preservation checks against main

The official cover, existing empirical image/data assets and model contributor files are byte-identical. Viết's implementation text from the numerical-environment section onward, quantitative results and statistical interpretation are retained. Layout-only wrappers keep two paragraphs intact without altering their wording. The two original empirical abstract paragraphs, original conclusion findings and the complete Phase 2 plan are retained.

All six global-planner PDF figures match their recorded SHA-256 hashes and current navigation-archive copies byte for byte. The nine native TikZ diagrams are unchanged by this integration; their declared geometry remains distinct from experimental evidence.

## Build and visual review

Built with Tectonic using the existing university template and Latin Modern fonts. The active input graph contains 48 files, 101 labels and 35 bibliography entries. Every reference and citation resolves, with no duplicate labels, missing characters, overfull boxes or oversized floats. Poppler confirms that all 59 font objects are embedded, including Type 3 fonts in original empirical plots.

Reviewed the cover and contents, theory/configuration flow, mathematical alignment, nine navigation diagrams, requirement table, original planner plots, controller evidence table and transitions to PPO/SAC results. Corrected the AMCL figure/explanation order, one model-paragraph widow and a confirmation paragraph interrupted by a floating table page. Captions remain short for the navigation figures, with interpretation in the following text.

Reproduction command from the repository root:

```sh
tectonic -X compile \
  -Z search-path=/usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/cm \
  --keep-logs --outdir ../robot-aplus-report-preview main.tex
```

The extra font search path is specific to the local cache; a full TeX installation can use the `latexmk` command in the root README.

## Evidence scope

This revision edits and verifies the report; it does not execute a new ROS, Gazebo, controller or hardware benchmark. Existing Dijkstra/A* archive findings support the stated static-map planner decision. Historical controller summaries concern older configurations and lack the raw trial archives needed for independent verification. Selecting among the current RPP/DWB/MPPI profiles and completing the common Nav2–PPO/SAC comparison require the benchmarks defined in Chapter 5.
