# Khang's Navigation Theory Report

The English report **Theoretical Foundations of Indoor Mobile Robot Navigation** is grounded in commit `818ec3e6009e70f818bb26c59a527a43a506121b` of `Thai-Khang-CE/Autonomous-Robot-Aplus`, branch `khangn/dev/navigation`.

## Reading order

1. **Introduction and system overview:** navigation objectives, NAV-1–NAV-6 requirements, design alternatives, system layers, AMCL/SLAM operating modes, Behavior Trees, replanning and recovery.
2. **Motion and localization:** coordinate transforms, differential-drive kinematics, the instantaneous center of curvature, odometry, LiDAR, AMCL candidate poses and particle updates, and SLAM scan matching and loop closure.
3. **Environment representation:** occupancy grids, grid coordinates, footprints, configuration space, marking/clearing, inflation, and rolling local windows.
4. **Global planning:** graph costs, Dijkstra, A*, heuristic conditions, and NavFn realization.
5. **Local control:** Pure Pursuit/RPP, DWA/DWB, MPPI, velocity smoothing, and goal/progress conditions.
6. **Experimental evidence and navigation decisions:** audited environments and methods, unchanged Dijkstra/A* figures, planner-selection consequences, historical controller observations, criteria for a new comparison, and the shared Nav2–DRL baseline.
7. **Conclusions and appendices:** primary references, configuration/source traceability, and advanced NavFn notes.

Each topic presents its theory and worked examples, followed immediately by the corresponding Aplus configuration. Numerical teaching examples state their assumptions. Short figure captions identify the subject; the explanations and qualifications follow the figures.

## Build

Use `Khang_Navigation_Report.tex` for the standalone report and `main.tex` for the shared team manuscript. From the repository root:

    mkdir -p ../khang-navigation-build
    tectonic --keep-logs --outdir ../khang-navigation-build Khang_Navigation_Report.tex

If a local Tectonic font-cache lookup fails and the TeX Live font directory is available, add the optional search-path flag:

    tectonic --keep-logs -Z \
      search-path=/usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/cm \
      --outdir ../khang-navigation-build Khang_Navigation_Report.tex

With a complete TeX Live installation, XeLaTeX can be selected through `latexmk`:

    latexmk -xelatex -interaction=nonstopmode -halt-on-error \
      -outdir=../khang-navigation-build Khang_Navigation_Report.tex

## Diagrams and source traceability

Analytical diagrams are native TikZ inputs under [navigation/figures/tikz](navigation/figures/tikz/). They compile with the report and inherit its Latin Modern fonts. This includes the configured eight-vertex footprint and padding, the AMCL particle cycle, and the planning/control schematics. Diagram assumptions and sources are recorded in [provenance_figures.json](navigation/figures/tikz/provenance_figures.json), [provenance_controllers.json](navigation/figures/tikz/provenance_controllers.json), and [provenance_feedback.json](navigation/figures/tikz/provenance_feedback.json). The feedback sequence shows successive qualitative robot poses and headings; it is not a measured trajectory.

The six benchmark PDFs under `navigation/figures/benchmark/` remain byte-for-byte copies of `Evaluation_GPL/figures/overview/` at the pinned source revision. Their original paths and SHA-256 hashes remain in `navigation/figures/benchmark/provenance.json`.

Compact numerical citations in the text expand into full paths and line ranges in `navigation/source_locations.tex`. [SOURCE_MAP.md](navigation/SOURCE_MAP.md), `navigation/source_traceability.json`, and `navigation/configuration_snapshot.json` retain the evidence links and inspected configuration. `navigation/VALIDATION.md` records document checks.

## Evidence boundaries

The archived global-planner experiments use a stationary robot and explicit starts supplied to `ComputePathToPose`. They measure planning, rather than completed physical navigation. The baseline timing campaign and instrumented cell-counting campaign remain separate.

The controller protocol's 27 pilot trials and 4,200 main trials describe a documented experimental design, not completed results. The tuning note's separate V1, partial V2 and V3 development outcomes are explicitly historical, author-reported observations whose raw archives are unavailable. The current V2 RPP and DWB settings require a fresh benchmark even if those old archives are later verified. A criterion table defines completion, contact, settled endpoint precision, tracking, motion quality, resource usage and repeatability without inventing new acceptance thresholds.

The supplied worlds.zip was checked against the global archive: all 39 v3 SDF/map triplets match, and the audited 28-world test set excludes validation overlaps. These are static obstacle worlds. The audit script and findings are in `navigation/audit_worlds.py` and `navigation/worlds_audit.*`.

The shared manuscript incorporates report main at `fecce8a4dfa08693fcc5818076c28106e5d8a599`, preserving its PPO/SAC analyses, integration checks, Open pilot and phase plan. Navigation is integrated through requirements, design, methodology, results and future qualification, with the detailed derivations retained in this standalone report.
