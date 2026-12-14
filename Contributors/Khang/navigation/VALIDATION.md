> Historical standalone/export record. The current single team manuscript is `main.tex`; see the repository-root [VALIDATION.md](../../../VALIDATION.md).

# Report validation record

Revision: navigation evidence, current V2 mapping and shared report integration.
Date: December 14, 2026.
Navigation source: `818ec3e6009e70f818bb26c59a527a43a506121b`.
Shared report main integrated: `fecce8a4dfa08693fcc5818076c28106e5d8a599`.
Nav2 reference implementation: `362ed55ebd28a548a3eeac55287731697ce2a52f` (not asserted to be the installed experimental binary).

## Documents and integration

- Standalone English navigation report: **108 pages**, 72 bibliography entries and 134 unique labels.
- Shared English manuscript: **94 pages**, 41 bibliography entries and 68 unique labels.
- Both LaTeX entry points compile successfully with Tectonic. Final logs have no undefined references or citations, missing characters, multiply-defined labels, overfull boxes or oversized floats. The reviewed PDF pages contain no detected text outside page bounds.
- Visual review covers the revised contents and requirements, current RPP/DWB mappings, controller evidence table, environment descriptions, conclusions, source appendix, and shared navigation integration. Orphan continuation pages and a paragraph split by the shared architecture figure were corrected. The source-index longtable repeats only column headings after its first page.
- Latest main's generated RL result tables and outcome appendix remain byte-identical to main. Its statistical interpretation and proposed Phase 2 plan are retained. Navigation enters the shared requirements, design, methodology, results and future qualification instead of appending the entire individual report.

## Current configuration and theory mapping

- Parsed Nav2 parameters and all controller profiles in `configuration_snapshot.json` match the committed source.
- RPP now declares `stateful: true` and `rotate_to_heading_angular_vel: 0.30`. DWB adds `Oscillation.oscillation_reset_angle: 0.8`; it still does not override the trajectory generator.
- The specific discrepancy observed at `d3531e8` is resolved. That dated finding remains historical in `controller_evidence_audit.md`; it is not stated as a current source conflict.
- Each topic presents theory and formulas before its corresponding ROS 2 configuration. Requirements NAV-1–NAV-6 connect implementation, evidence and the shared baseline.
- Historical controller studies concern earlier configurations. Recovering them could validate historical claims but cannot qualify current settings. A new frozen benchmark remains required, and its execution does not depend on recovering old logs.

## Source and diagram checks

- **29 source files**, **95 compact source-citation wrappers**, **141 anchor occurrences** and **131 distinct source locations** resolve at the pinned project or Nav2 revision. All 15 changed anchor ranges were reviewed for semantic support before regenerating `source_traceability.json`, `SOURCE_MAP.md` and `source_locations.tex`.
- Both documents have no unresolved citation or cross-reference keys. Two uncited standalone bibliography entries are retained; this is not an unresolved reference.
- All **six original benchmark PDFs** match the source checkout, their historical origin and the current pinned Git bytes. Their origin manifest is preserved rather than rewritten as if the images were newly produced.
- All **nine native TikZ diagram files** match their declared provenance. Checks cover Dijkstra path cost 7, raw/padded footprint geometry, AMCL candidate-pose semantics, Pure Pursuit geometry and successive poses, DWA intervals, DWB swept-disc geometry, MPPI weights and first predicted state, the 12-update smoother ramp, and the new qualitative feedback pose/heading sequence.
- The feedback schematic has no physical length/time scale or executed-trajectory claim. Its qualitative coordinates are not interpreted as measured motion; final rendered layout was inspected.
- Three local upstream caches contain one extra trailing blank line. Cited ranges use verified official pinned bytes, so the extra cache newline does not change the source evidence.

## World and global-planner archive audit

- Supplied `worlds.zip` SHA-256: `d870a536c4b739db6f6616c3ed1290000043234027e7923847920d4645755ee9`.
- All **39** v3 SDF/YAML/PGM triplets match the GPL archive; all 39 maps reproduce the static SDF box rasterization at 0.10 m cell centers. All **78** archived manifest identities and **390** route-coordinate records check out.
- The retained analysis has **28 test worlds and 280 routes** after excluding nine validation layouts and two overlapping test-labelled layouts. These benchmark obstacles are static, including objects named `crossing_obstacle` and `patrol_obstacle`.
- The existing offline archive verifier passed: **46,800 measurements, 390 routes, seven metrics, 44 excluded pairs**; artifact verification covered 628 links, 204 PDFs, 203 SVGs and 203 PNGs. `Evaluation_GPL` has the identical Git tree at d3531e8 and 818ec3e, so the config-only push changes none of that audited archive.
- Both planners return valid paths for all 8,400 measured test requests each. Paired timing/geometry use 8,388 matched baseline pairs; cell counts use 8,384 matched instrumented pairs. The reported 31.68% and 67.72% reductions are medians of within-route reductions, not ratios of aggregate medians.
- Baseline timing and instrumented counts remain separate. Pre-request hash equality is not claimed to freeze the planner's internal grid throughout execution. Planner outputs are not measured driven trajectories.

## Experimental boundaries

This revision performs source inspection, static analysis, mathematical checks, archived-data auditing and document compilation. It executes **no new ROS/Gazebo, controller campaign or hardware motion experiment**, and it does not claim to have run the new navigation unit test.

The tuning note's V1/partial V2/V3 results are attributed historical observations because linked raw archives are absent. Reported denominators, successful-only subsets, partial coverage and reused development cases remain explicit. The current protocol's 27 pilot and planned 4,200 main trials are not relabelled as completed data. Qualification under a common Nav2–DRL task remains a separate benchmark with matched system conditions.

## Export checksums

| Export | Pages | SHA-256 |
| --- | ---: | --- |
| `Khang_Navigation_Report_EN.pdf` | 108 | `dc5b9839f38805aab333d9065a3d9361326f7ccf5530875f59aa5ce7036fe21f` |
| `Robot_Aplus_Shared_Report_Updated.pdf` | 94 | `ae77e41345103de8184e0dc019f4e097332a2ac8fede4169fad7da33e4b32e6b` |
