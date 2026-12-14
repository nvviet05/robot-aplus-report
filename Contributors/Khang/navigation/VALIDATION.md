# Report validation record

Revision: topic-local configuration, native LaTeX illustrations and concise captions.
Date: December 14, 2026.
Source revision: `ddce1b0ed8390a645def5406ff3a14fa1de36df5`.

## Documents

- Standalone English navigation report: **99 pages**, with **67 bibliography entries**.
- Shared English manuscript: **86 pages**, with the revised navigation background in Chapter 2.
- Both documents compiled successfully with Tectonic. Final TeX logs contain no undefined references or citations, missing-character warnings, duplicate labels, overfull boxes or oversized floats. Narrow-column underfull notices were reviewed visually.
- Visual review covered the early architecture and behavior-tree diagrams, AMCL particle sequence, configured footprint, weighted Dijkstra graph and single-line table headers, Pure Pursuit equations, five controller diagrams, adjacent benchmark interpretation, source appendix and the condensed shared-report chapter.

## Structure and typography

- Navigation architecture, AMCL/SLAM operating modes, Behavior Trees, replanning and recovery are introduced in Chapter 1.
- Each mathematical topic is followed by its corresponding ROS 2 interpretation and configuration in the same section. The former separate configuration chapter is removed.
- Explanatory figures compile directly from native TikZ and inherit the report serif and mathematical fonts. The former Matplotlib controller assets and generator are removed.
- Figure captions briefly identify what is shown. Assumptions, source attribution and detailed interpretation follow in normal prose; the original benchmark figures are kept beside their explanations.
- Compact numeric citations replace long code-path footnotes. Full paths and merged line intervals are retained in Appendix A, with exact per-chapter anchors in SOURCE_MAP.md and source_traceability.json.

## Source and mathematical checks

- **26 source files and 119 location occurrences** resolve at the pinned project or Nav2 reference commit. SOURCE_MAP.md retains **112 distinct chapter/source-range entries**.
- The standalone document has **116 unique labels** and **67 bibliography entries**; the shared document has **56 labels** and **36 bibliography entries**. No cross-reference or citation keys are missing.
- All **six original benchmark PDFs** match their source checkout and pinned Git objects byte for byte; figures/benchmark/provenance.json retains their checksums.
- All **eight native TikZ figure files** match their provenance hashes and declared inputs. The private previews fit within 15.8 cm without clipping; the final report includes the corrected 3 s DWB horizon.
- Checks cover the Dijkstra path cost of 7, raw/padded footprint geometry, qualitative AMCL candidate-pose semantics, Pure Pursuit circle and successive poses, DWA intervals, DWB swept-disc exclusion geometry, normalized MPPI weights and first predicted state, and the 12-update smoother ramp.
- The exact configuration snapshot hashes remain unchanged. Raw footprint radii are 0.155 m / 0.2080865205 m; padded radii are 0.165 m / 0.2220360331 m.
- Three local upstream-source caches contain one extra trailing blank line relative to the official pinned blobs. The cited ranges were verified against the official bytes; the cited content is identical.

## Experimental scope

- The previously completed offline archive verification passed for 46,800 measurements, 390 routes, seven metrics and 44 excluded pairs; artifact checks covered 628 links, 204 PDFs, 203 SVGs and 203 PNGs. This revision verifies the six included original PDFs again against committed bytes.
- Baseline timing and geometry remain separate from the instrumented cell-counting campaign. The pre-request grid-hash limitation is explicit.
- This report revision runs no new ROS/Gazebo or hardware motion experiment. Mathematical drawings do not establish measured tracking quality, critic rankings or executed trajectories. The controller protocol’s 27 pilot trials and planned 4,200 main trials are not presented as completed results.

## Export checksums

| Export | Pages | SHA-256 |
|---|---:|---|
| `Khang_Navigation_Report_EN.pdf` | 99 | `06d7bc9c6ef09731a45480d3fce22398ed1f816b8f941580435a1f712bb2d785` |
| `Robot_Aplus_Shared_Report_Updated.pdf` | 86 | `c2ec4ac7a03bbb8aaec5e45287f729afcea4cf71ec8472832009dece15ba38fa` |
