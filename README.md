# Robot Aplus

**Deep Reinforcement Learning-Based Autonomous Mobile Robot for Indoor Navigation**

Ho Chi Minh City University of Technology · Faculty of Computer Science and Engineering · HK261-DAGD1-227

## Building the English manuscript

Start at `main.tex`. Use a UTF-8 editor and a recent TeX Live installation with LuaLaTeX, Latin Modern, TikZ, latexmk and the LaTeX extra packages. Install Times New Roman locally under its applicable license. In WSL the source can read the installed Windows fonts. A private `font-path.tex` may specify an alternative location for the same font using `\setmainfont`.

```sh
latexmk -lualatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

This creates the A4 faculty-review copy in `main.pdf`. The portable pdfLaTeX preview uses substitute fonts and a compact opening for the repository's existing preview check. Its pagination differs. Use the LuaLaTeX copy to review the printed layout.

## Editing as a team

The cover and front matter are in `Intro/`. The chapter files in `Contents/` include modules from `Contributors/`. Edit the included modules for the robot model and navigation studies. The figures in `Images/` combine editable TeX diagrams and plots reconstructed from experimental records. The bibliography is in `References.tex` and the appendices are in `Outro/`. Historical standalone manuscripts in the repository are independent of the build.

Coordinate changes to shared results across the abstract, comparison tables and conclusions. Review the PDF after changing plots or captions. Keep raw telemetry, model weights, builds and licensed fonts outside the source tree. [Traceability](TRACEABILITY.md) lists the experiments, inputs and evidence boundaries.
