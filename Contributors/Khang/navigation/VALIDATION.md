# Report validation record

Revision: theory-first restructuring and original benchmark figures.
Date: December 14, 2026.
Source revision: `ddce1b0ed8390a645def5406ff3a14fa1de36df5`.

## Documents

- Standalone English navigation report: **94 pages**, with **41 bibliography entries**.
- Shared English manuscript: **86 pages**, with the revised navigation background in Chapter 2.
- Both documents compiled successfully with Tectonic. Final logs contain no undefined references/citations, missing-character warnings, overfull boxes or oversized floats. Narrow-column underfull notices were reviewed visually.
- Visual review covered the controller diagrams, benchmark figures, captions, worked examples, configuration tables, frame diagram, source notes and chapter transitions. Controller diagrams now appear beside their explanations.

## Evidence and mathematical checks

- **95 distinct chapter/source-range references** (98 occurrences) have valid paths and line ranges at the pinned commit.
- **106 labels** have no duplicates or missing cross-references; all cited bibliography keys resolve.
- Chapters 1–4 contain theory, citations and declared mathematical examples, without repository-source footnotes or YAML parameter listings. Configuration mapping is collected in Chapter 5.
- All **six original benchmark PDFs** match both the source checkout and committed Git objects byte for byte. Their paths and SHA-256 values are recorded in figures/benchmark/provenance.json.
- All five controller diagrams were checked visually. Their ten PDF/PNG hashes, byte sizes and generator-script hash match figures/controller_diagrams_provenance.json.
- Mathematical checks cover the Pure Pursuit circle, the DWA reachable intervals, continuous arc/obstacle intersection in the DWB teaching example, normalized MPPI weights and the 12-update command ramp. No DWB critic scores or controller ranking are invented.
- The Dijkstra example yields path cost 7. Heuristic conditions, stopping-distance comparison and the straight-motion limit are stated explicitly.
- The source snapshot hashes remain unchanged. Raw footprint radii are 0.155 m / 0.2080865205 m; padded radii are 0.165 m / 0.2220360331 m.

## Archived experiments

- The previously completed offline archive verification passed for 46,800 measurements, 390 routes, seven metrics and 44 excluded pairs. Its artifact checks covered 628 links, 204 PDFs, 203 SVGs and 203 PNGs. This revision additionally verifies the six included original PDFs against their committed source bytes.
- Baseline timing and geometry remain separate from the instrumented cell-counting campaign. The weaker pre-request grid-hash guarantee is stated explicitly.
- No new ROS/Gazebo motion experiment was run for the report. The controller protocol’s 27 pilot trials and planned 4,200 main trials are not presented as completed measurements.

## Export checksums

| Export | Pages | SHA-256 |
|---|---:|---|
| `Khang_Navigation_Report_EN.pdf` | 94 | `25d8dd7fd59aed24a67f0cf5ab9f25d736a4a48d5e74b21b587ba058e3fa3895` |
| `Robot_Aplus_Shared_Report_Updated.pdf` | 86 | `2d5fa2fa9f9f20170372f2fbbc5a4d66bcb0189dff0d8e162770ee3abaad35b1` |
