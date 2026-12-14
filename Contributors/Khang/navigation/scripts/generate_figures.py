#!/usr/bin/env python3
"""Generate exact mathematical illustrations, not ROS/Gazebo measurements.

Run from any directory. Dependencies: numpy, matplotlib.
The geometry comes from the adjacent immutable configuration snapshot.
"""
from __future__ import annotations

import heapq
import itertools
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, Polygon
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
CONFIG = json.loads((ROOT / "configuration_snapshot.json").read_text())
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
    "savefig.bbox": "tight",
})
TEAL, BLUE, AMBER = "#0F6B5D", "#123D76", "#D9822B"


def radii(poly):
    near = float("inf")
    for a, b in zip(poly, np.roll(poly, -1, axis=0)):
        d = b - a
        t = np.clip(-np.dot(a, d) / np.dot(d, d), 0, 1)
        near = min(near, np.linalg.norm(a + t * d))
    return float(near), float(np.linalg.norm(poly, axis=1).max())


def geometry():
    raw = np.array(CONFIG["footprint"], dtype=float)
    padded = raw + np.sign(raw) * CONFIG["padding"]
    rin, rout = radii(padded)
    r0, r1 = radii(raw)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), layout="constrained")
    ax = axes[0]
    ax.add_patch(Polygon(padded, facecolor=TEAL, alpha=.12, edgecolor=TEAL))
    ax.add_patch(Polygon(raw, fill=False, edgecolor=BLUE, linewidth=2, label="Original footprint"))
    ax.plot(*np.vstack([padded, padded[0]]).T, color=TEAL, linewidth=1.5, label="After 0.01 m padding")
    ax.add_patch(Circle((0, 0), rin, fill=False, edgecolor=AMBER, linestyle="--", label=f"Inscribed: {rin:.3f} m"))
    ax.add_patch(Circle((0, 0), rout, fill=False, edgecolor="#64748B", linestyle=":", label=f"Circumscribed: {rout:.3f} m"))
    ax.annotate("", xy=(.26, 0), xytext=(0, 0), arrowprops={"arrowstyle": "->", "color": BLUE})
    ax.annotate("", xy=(0, .26), xytext=(0, 0), arrowprops={"arrowstyle": "->", "color": BLUE})
    ax.text(.265, 0, "+x", va="center", fontsize=9)
    ax.text(0, .265, "+y", ha="center", fontsize=9)
    ax.scatter([0], [0], color=BLUE, s=12)
    ax.set(xlim=(-.28, .30), ylim=(-.28, .30), xlabel="Body-frame x (m)", ylabel="Body-frame y (m)", title="a. Geometry from configuration")
    ax.set_aspect("equal")
    ax.grid(alpha=.2)
    ax.legend(fontsize=8, loc="lower left", framealpha=.95)
    ax = axes[1]
    inflation = CONFIG["inflation"]
    k = inflation["cost_scaling_factor"]
    radius = inflation["inflation_radius"]
    d = np.linspace(0, .85, 3000)
    cost = np.where(d == 0, 254, np.where(d <= rin, 253, np.where(d <= radius, np.floor(252*np.exp(-k*(d-rin))), 0)))
    ax.plot(d, cost, color=TEAL, linewidth=2)
    ax.axvline(rin, color=AMBER, linestyle="--", linewidth=1)
    ax.axvline(radius, color="#64748B", linestyle=":", linewidth=1)
    ax.axvspan(0, rin, color=AMBER, alpha=.08)
    for dist in [.30, .50]:
        val = int(252*np.exp(-k*(dist-rin)))
        ax.scatter([dist], [val], color=BLUE)
        ax.annotate(f"({dist:.2f} m, {val})", (dist, val), xytext=(6, 10), textcoords="offset points", fontsize=9)
    ax.text(rin+.012, 239, "r_in = 0.165 m", fontsize=9)
    ax.text(radius-.02, 210, "R_infl = 0.70 m", rotation=90, ha="right", va="center", fontsize=9)
    ax.set(xlim=(0, .85), ylim=(-5, 265), xlabel="Distance to obstacle cell d (m)", ylabel="Internal cost", title="b. Inflation cost with k = 3.0 m⁻¹")
    ax.grid(alpha=.2)
    fig.savefig(OUT / "footprint_and_inflation.pdf")
    fig.savefig(OUT / "footprint_and_inflation.png", dpi=180)
    plt.close(fig)
    return {"raw_radii_m": [r0, r1], "padded_radii_m": [rin, rout], "plot_type": "mathematical illustration from configuration"}


def search(blocked, start, goal, astar):
    serial = itertools.count()
    def h(p):
        return abs(p[0]-goal[0])+abs(p[1]-goal[1]) if astar else 0
    queue = [(h(start), h(start), next(serial), 0, start)]
    dist, parent, closed = {start: 0}, {}, set()
    while queue:
        _, _, _, g, u = heapq.heappop(queue)
        if u in closed or g != dist[u]:
            continue
        closed.add(u)
        if u == goal:
            path = [u]
            while path[-1] != start:
                path.append(parent[path[-1]])
            return list(reversed(path)), closed, g
        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            v = (u[0]+dx, u[1]+dy)
            if not (0 <= v[0] < blocked.shape[1] and 0 <= v[1] < blocked.shape[0]) or blocked[v[1], v[0]]:
                continue
            alt = g + 1
            if alt < dist.get(v, float("inf")):
                dist[v], parent[v] = alt, u
                heapq.heappush(queue, (alt+h(v), h(v), next(serial), alt, v))
    raise RuntimeError("Illustration goal is unreachable")


def graph_illustration():
    blocked = np.zeros((21, 29), dtype=bool)
    blocked[[0, -1], :] = True
    blocked[:, [0, -1]] = True
    blocked[1:16, 14] = True
    blocked[19:, 14] = True
    blocked[10:13, 6:10] = True
    start, goal = (3, 4), (25, 12)
    cases = [search(blocked, start, goal, algo) for algo in [False, True]]
    assert cases[0][2] == cases[1][2]
    stats = {"graph": "4-connected, uniform unit edge cost", "heuristic": "Manhattan; tie-breaking by lower h, then insertion", "kind": "illustration, not NavFn experiment"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.9), layout="constrained")
    for ax, title, (path, expanded, cost) in zip(axes, ["Dijkstra", "A*"], cases):
        assert path[0] == start and path[-1] == goal
        assert all(not blocked[y, x] for x, y in path)
        assert all(abs(a[0]-b[0])+abs(a[1]-b[1]) == 1 for a, b in zip(path, path[1:]))
        data = np.zeros_like(blocked, dtype=int)
        for x, y in expanded:
            data[y, x] = 1
        data[blocked] = 2
        ax.imshow(data, origin="lower", interpolation="nearest", cmap=ListedColormap(["#F7F6F2", "#B8D8CF", "#334155"]), vmin=0, vmax=2)
        xy = np.array(path)
        ax.plot(xy[:, 0], xy[:, 1], color=AMBER, linewidth=2, label="Solution path")
        ax.scatter(*start, color=TEAL, marker="o", s=75, edgecolors="white", zorder=5, label="Start")
        ax.scatter(*goal, color=BLUE, marker="*", s=130, edgecolors="white", zorder=5, label="Goal")
        ax.set(title=f"{title}: {len(expanded)} processed vertices; cost {cost}", xlabel="Column index", ylabel="Row index")
        ax.set_xticks(np.arange(-.5, 29, 1), minor=True)
        ax.set_yticks(np.arange(-.5, 21, 1), minor=True)
        ax.grid(which="minor", color="white", alpha=.25, linewidth=.4)
        ax.tick_params(which="minor", bottom=False, left=False)
        ax.legend(loc="upper left", fontsize=8, framealpha=.9)
        stats[title] = {"expanded_vertices": len(expanded), "path_cost": cost, "path_vertices": len(path)}
    fig.savefig(OUT / "graph_search_comparison.pdf")
    fig.savefig(OUT / "graph_search_comparison.png", dpi=180)
    plt.close(fig)
    return stats


if __name__ == "__main__":
    result = {"source_commit": CONFIG["source_commit"], "geometry": geometry(), "graph": graph_illustration()}
    (OUT / "provenance.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
