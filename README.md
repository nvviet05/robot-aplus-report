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

The standalone English thesis-style report starts at `Khang_Navigation_Report.tex`. It is grounded in the navigation source at commit `ddce1b0` and explains theory and worked examples before a separate ROS 2 configuration chapter. It includes five source-grounded controller diagrams, six original benchmark figures and primary references. See [the contributor guide](Contributors/Khang/README.md) for its structure and build commands, and [the source map](Contributors/Khang/navigation/SOURCE_MAP.md) for evidence links. The shared English manuscript also includes an expanded Nav2 background section.
