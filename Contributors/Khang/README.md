# Khang's Navigation Theory Report

The detailed academic report **Theoretical Foundations of Indoor Mobile Robot Navigation** is written entirely in English and grounded in commit `ddce1b0ed8390a645def5406ff3a14fa1de36df5` of `khangn/dev/navigation`.

## Reading and building

- Standalone document: `Khang_Navigation_Report.tex` in the repository root.
- Detailed chapters: `Contributors/Khang/navigation/`.
- Shared manuscript: `main.tex`, with a condensed navigation background included through `navigation_theory_summary.tex` in Chapter 2.

From the repository root, use a complete TeX Live installation:

    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=../khang-navigation-build Khang_Navigation_Report.tex

Alternatively, use Tectonic:

    tectonic -X compile --keep-logs --outdir ../khang-navigation-build Khang_Navigation_Report.tex

In Overleaf, select `Khang_Navigation_Report.tex` as the main document for this report, or `main.tex` for the shared manuscript. The font setup supports pdfLaTeX and Unicode engines while retaining the Latin Modern family.

## Contents

1. Differential-drive kinematics, odometry, TF, ROS 2, LiDAR, AMCL and SLAM.
2. Occupancy grids, configuration space, footprint geometry, costmaps and inflation.
3. Dijkstra, A*, heuristics, NavFn and geometric path verification.
4. DWA/DWB, RPP, MPPI, goal checking, velocity smoothing and Collision Monitor.
5. System architecture, behavior trees, processing rates, metrics and archived planner evidence.
6. Conclusions, primary references and a configuration traceability appendix.

## Sources and illustrations

`navigation/SOURCE_MAP.md` links report sections to source files and line ranges. `navigation/configuration_snapshot.json` records configuration values, source revisions and SHA-256 checksums. Mathematical examples and design diagrams are identified separately from archived measurements.

Regenerate the mathematical illustrations with:

    python Contributors/Khang/navigation/scripts/generate_figures.py

Dependencies: Python, NumPy and Matplotlib. The script reads the included configuration snapshot and does not require ROS or Gazebo. `figures/provenance.json` records the geometry calculations and illustrative graph-search results.

## Relationship to the shared manuscript

This report describes Khang's profile at the recorded commit. PPO/SAC measurements, stationary integration, Open pilots and command-supervisor results in the shared manuscript belong to their own historical configurations. The update clarifies that boundary, preserves the historical evidence and does not introduce controller rankings without corresponding execution data.
