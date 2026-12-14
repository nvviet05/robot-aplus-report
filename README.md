# Robot Aplus academic report

The editable manuscript starts at `main.tex`. Use this repository as the shared report source. Git commits track revisions, and local builds provide PDF previews.

## Overleaf

1. Link your GitHub account in Overleaf Account Settings. GitHub sync requires Overleaf Premium.
2. Select **New Project → Import from GitHub**, then select `nvviet05/robot-aplus-report`.
3. Set the main document to `main.tex` and the compiler to pdfLaTeX.
4. Use **Integrations → GitHub** to pull changes from GitHub or push edits from Overleaf.

Sync before editing on the other platform. If the team already has an Overleaf project, bring any unsynced edits into this repository before importing it as a new project.

## Local build

From the repository root, build with:

```sh
mkdir -p ../robot-aplus-report-preview
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=../robot-aplus-report-preview main.tex
```

The preview is saved as `../robot-aplus-report-preview/main.pdf`.

## One integrated team report

`main.tex` is the submission and review entry point. The report extends the existing team manuscript on `main`, preserving the university cover, PPO/SAC derivations and numerical results, Gazebo integration evidence, and Phase 2 plan. Navigation material is part of the same chapter structure:

- **Chapter 2:** mapping, AMCL, footprints and costmaps, Dijkstra/A*, RPP, DWB and MPPI; each topic introduces the theory before its ROS 2 configuration.
- **Chapter 4:** implementation choices and interfaces, linked to the theory without duplicating it.
- **Chapter 5:** environments, measurement definitions, component experiments and the common comparison design.
- **Chapter 6:** the original planner figures and findings, historical controller limitations, PPO/SAC results, and system-level interpretation.
- **Chapter 7:** combined conclusions and the remaining validation work within the existing team plan.

Project-code references use a single GitHub bibliography entry. Academic and official documentation references remain distinct. Native TikZ diagrams use the report fonts and short captions; the six original global-planner benchmark PDFs remain unchanged.

The current RPP/DWB profiles were checked against navigation commit `818ec3e`; selecting among current RPP, DWB and MPPI still requires a new benchmark. Historical tuning summaries describe earlier configurations and do not establish current-profile performance.

See [the navigation module guide](Contributors/Khang/README.md), [requirements traceability](TRACEABILITY.md), and [validation record](VALIDATION.md). The older standalone navigation manuscript is retained as historical drafting material; it is not a second submission or a required companion to `main.tex`.


## Additional Navigation detail and Gazebo imagery
The shared Chapter 2 and Chapter 4 content is being extended using
\`Contributors/Khang/navigation_*_depth.tex\` modules; the standalone Khang report is not the submission.
Screenshots must be taken from real Gazebo/RViz runs, not generated illustrations.
See \`Contributors/Khang/GAZEBO_CAPTURE_GUIDE.md\` for the exact views needed and the configuration information to attach.
