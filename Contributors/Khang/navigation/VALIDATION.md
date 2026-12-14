# Report validation record

Date: December 14, 2026.
Source revision: `ddce1b0ed8390a645def5406ff3a14fa1de36df5`.

## Documents

- Standalone navigation report: **60 pages**, entirely in English, with **41 bibliography entries**.
- Shared English manuscript: **84 pages**, including the expanded navigation background.
- Both documents compiled successfully with Tectonic. Final logs contain no undefined references/citations, missing characters, overfull boxes or oversized-float warnings. Underfull-box notices remain in narrow table cells; the relevant pages were inspected visually.
- Visual checks covered the cover, contents, notation, coordinate-frame diagram, geometric illustrations, controller tables and equations, architecture, archived-results table, references and appendix. Source notes in floating tables are inline links; other footnotes remain intact on one page.

## Evidence checks

- 90 repository source references have valid paths and line ranges at the pinned commit.
- Citation keys, cross-references and labels were checked for missing or duplicate entries.
- Figure generation checks valid four-connected paths with identical cost 38: Dijkstra processes 383 vertices and A* processes 194 in the illustrative graph. These are mathematical illustrations, not NavFn or Gazebo measurements.
- Footprint calculations reproduce raw radii 0.155 m / 0.2080865205 m and padded radii 0.165 m / 0.2220360331 m.
- The source repository's offline `verify_report.py` passed for 46,800 archived measurements, 390 routes, seven metrics and 44 excluded pairs. Its artifact checks covered 628 links, 204 PDF files, 203 SVG files and 203 PNG files.
- No ROS/Gazebo motion experiment was executed for this documentation update. The controller protocol's 27 pilot trials and planned 4,200 main trials are not presented as completed measurements.

## Export checksums

| Export | SHA-256 |
|---|---|
| `Khang_Navigation_Report_EN.pdf` | `11caecc3d8e47d045f20c2fb81466d8e877d1181947b0d1ee437a9e2431c8414` |
| `Robot_Aplus_Shared_Report_Updated.pdf` | `d21bd9471495c56173a7162beed0bcba994f70a9f5f832a1f4dd0cc42d797d71` |
