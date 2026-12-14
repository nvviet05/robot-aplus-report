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


## Khang navigation theory report

The standalone English report starts at `Khang_Navigation_Report.tex` and is grounded in navigation source commit `818ec3e`. It opens with the navigation architecture, AMCL/SLAM modes, and Behavior Tree coordination, then explains each theory topic and its Aplus configuration together.

Native TikZ diagrams inherit the document fonts, use short captions, and are explained in the following text. The six original benchmark figures remain unchanged. Compact numerical source citations are expanded into paths and line ranges in the source appendix.

See [the contributor guide](Contributors/Khang/README.md) for the reading order, Tectonic and XeLaTeX build commands, and the optional local font-cache search-path workaround. [The source map](Contributors/Khang/navigation/SOURCE_MAP.md) records evidence links. The shared English manuscript combines `main` at `fecce8a4` with navigation requirements, design rationale, audited benchmark environments and results, historical controller limitations, and the plan to qualify the classical baseline. The current V2 controller profiles require a new benchmark; old tuning results are not presented as their measured performance.
