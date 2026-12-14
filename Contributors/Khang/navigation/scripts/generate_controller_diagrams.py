#!/usr/bin/env python3
"""Generate five analytical controller teaching diagrams.

These figures are original explanatory drawings from cited equations and source
code. They do not contain ROS/Gazebo measurements, benchmark results, or inferred
Robot Aplus settings. Existing benchmark and configuration figures are untouched.

Run from any directory:
    python scripts/generate_controller_diagrams.py
Dependencies: Python 3, NumPy, Matplotlib.
Outputs: vector PDFs, PNG review copies, and controller_diagrams_provenance.json.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Arc, Circle, FancyArrowPatch, FancyBboxPatch, Rectangle
from matplotlib.path import Path as MplPath
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
WIDTH_IN = 6.2
NAV2_COMMIT = "362ed55ebd28a548a3eeac55287731697ce2a52f"
NAV2 = f"https://github.com/ros-navigation/navigation2/blob/{NAV2_COMMIT}/"
ALLOWED_STEMS = {
    "pure_pursuit_geometry",
    "dynamic_window_example",
    "dwb_rollout_principle",
    "mppi_receding_horizon",
    "velocity_smoothing_principle",
}
INK = "#183044"
BLUE = "#185980"
TEAL = "#087F78"
ORANGE = "#B95420"
RED = "#AB3D3D"
GRAY = "#687784"
PALE_BLUE = "#E9F2F7"
PALE_TEAL = "#E5F3EF"
PALE_ORANGE = "#FAEEE5"
PALE_GRAY = "#F3F5F6"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "legend.fontsize": 9,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.edgecolor": GRAY,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": None,
    "savefig.facecolor": "white",
})

SOURCES = {
    "rpp": {
        "title": "Regulated Pure Pursuit for Robot Path Tracking",
        "authors": "Steve Macenski, Shrijit Singh, Francisco Martin, Jonatan Gines",
        "year": 2023,
        "url": "https://arxiv.org/abs/2305.20026",
        "doi": "https://doi.org/10.1007/s10514-023-10097-6",
        "inspected_copy": "arXiv:2305.20026v1, PDF pp. 2-3 Eq. (3), p. 5 Eq. (7)",
        "inspected_pdf_sha256": "29acc8ff3cbdc039bf2c31eeb174773edf54ec979b7dfda0c3003e6caae445b6",
        "bibitem": "khang_rpp",
    },
    "dwa": {
        "title": "The Dynamic Window Approach to Collision Avoidance",
        "authors": "Dieter Fox, Wolfram Burgard, Sebastian Thrun",
        "year": 1997,
        "doi": "https://doi.org/10.1109/100.580977",
        "url": "https://www.cs.cmu.edu/~dfox/abstracts/colli-ieee.abstract.html",
        "inspected_copy": "23-page author manuscript, PDF p. 10 Eq. (15), dynamic window",
        "inspected_pdf_sha256": "7b398d18448ca622a4011957a57dd32714cc97c8e8f981a98722baafa7f68ff1",
        "bibitem": "khang_dwa",
    },
    "dwb_generator": {
        "title": "Nav2 DWB StandardTrajectoryGenerator",
        "commit": NAV2_COMMIT,
        "url": NAV2 + "nav2_dwb_controller/dwb_plugins/src/standard_traj_generator.cpp",
        "bibitem": "khang_dwb_generator",
    },
    "dwb_core": {
        "title": "Nav2 DWBLocalPlanner: generation and critic scoring",
        "commit": NAV2_COMMIT,
        "url": NAV2 + "nav2_dwb_controller/dwb_core/src/dwb_local_planner.cpp",
        "bibitem": "khang_dwb_critics",
    },
    "mppi_paper": {
        "title": "Information-Theoretic Model Predictive Control: Theory and Applications to Autonomous Driving",
        "authors": "Grady Williams, Paul Drews, Brian Goldfain, James M. Rehg, Evangelos A. Theodorou",
        "year": 2018,
        "doi": "https://doi.org/10.1109/TRO.2018.2865891",
        "url": "https://arxiv.org/abs/1707.02342",
        "bibitem": "khang_mppi",
    },
    "mppi_source": {
        "title": "Nav2 MPPI Optimizer",
        "commit": NAV2_COMMIT,
        "url": NAV2 + "nav2_mppi_controller/src/optimizer.cpp",
        "inspected_functions": [
            "evalControl", "optimize", "shiftControlSequence", "updateControlSequence"
        ],
        "inspected_lines": "169-200, 241-259, 419-451",
        "bibitem": "khang_mppi_impl",
    },
    "smoother": {
        "title": "Nav2 VelocitySmoother::applyConstraints",
        "commit": NAV2_COMMIT,
        "url": NAV2 + "nav2_velocity_smoother/src/velocity_smoother.cpp",
        "inspected_lines": "288-308",
        "bibitem": "khang_smoother",
    },
}


def blank_ax(fig, bounds):
    ax = fig.add_axes(bounds)
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    return ax


def new_figure(height, title):
    fig = plt.figure(figsize=(WIDTH_IN, height), facecolor="white")
    fig.suptitle(title, x=0.5, y=0.975, fontsize=12, fontweight="semibold")
    return fig


def footer(fig, text):
    fig.text(0.035, 0.025, text, ha="left", va="bottom",
             fontsize=9, color=GRAY, linespacing=1.25)


def arrow(ax, a, b, color=GRAY, lw=1.15, **kwargs):
    obj = FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=10,
                          linewidth=lw, color=color, **kwargs)
    ax.add_patch(obj)
    return obj


def flow_box(ax, xy, width, height, text, face=PALE_BLUE, edge=BLUE, size=9.5):
    x, y = xy
    ax.add_patch(FancyBboxPatch(
        (x, y), width, height, boxstyle="round,pad=0.008,rounding_size=0.025",
        facecolor=face, edgecolor=edge, linewidth=1.0))
    ax.text(x + width / 2, y + height / 2, text, ha="center", va="center",
            fontsize=size, linespacing=1.45)


def finish(fig, stem, record):
    if stem not in ALLOWED_STEMS:
        raise ValueError(f"Refusing to write unapproved figure name: {stem}")
    OUT.mkdir(parents=True, exist_ok=True)
    pdf = OUT / f"{stem}.pdf"
    png = OUT / f"{stem}.png"
    fig.savefig(pdf, bbox_inches=None, metadata={
        "Title": stem.replace("_", " "),
        "Subject": "Analytical instructional diagram; no experimental data",
        "Creator": "generate_controller_diagrams.py",
        "CreationDate": None,
        "ModDate": None,
    })
    fig.savefig(png, dpi=300, bbox_inches=None)
    record["physical_width_in"] = float(fig.get_figwidth())
    record["physical_height_in"] = float(fig.get_figheight())
    record["base_font_minimum_pt"] = 9
    record["outputs"] = {
        f.suffix[1:]: {
            "file": f"figures/{f.name}",
            "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            "bytes": f.stat().st_size,
        }
        for f in (pdf, png)
    }
    plt.close(fig)
    return record


def pure_pursuit_geometry():
    ld, alpha, v = 0.6, math.pi / 6, 0.2
    x, y = ld * math.cos(alpha), ld * math.sin(alpha)
    radius = ld / (2 * math.sin(alpha))
    curvature = 1 / radius
    omega = v * curvature
    assert math.isclose(x*x + (y-radius)**2, radius**2, abs_tol=1e-12)
    assert math.isclose(math.hypot(x, y), ld, abs_tol=1e-12)

    fig = new_figure(4.65, "Pure pursuit: circle, chord, and commanded curvature")
    ax = fig.add_axes([0.04, 0.21, 0.49, 0.70])
    ax.set(xlim=(-0.68, 0.84), ylim=(-0.15, 1.30), aspect="equal")
    ax.axis("off")
    ax.add_patch(Circle((0, radius), radius, fill=False, color=BLUE,
                        linewidth=1.25, linestyle=(0, (4, 3)), alpha=0.6))
    angle = np.linspace(-math.pi/2, -math.pi/2 + 2*alpha, 400)
    ax.plot(radius*np.cos(angle), radius + radius*np.sin(angle),
            color=BLUE, linewidth=2.8)
    arrow(ax, (0, 0), (0.78, 0), color=INK)
    arrow(ax, (0, 0), (0, 0.24), color=INK)
    ax.text(0.78, -0.045, r"$x_B$", ha="center", va="top", fontsize=11)
    ax.text(0.025, 0.18, r"$y_B$", ha="left", va="center", fontsize=11)
    ax.plot([0, x], [0, y], color=ORANGE, linewidth=1.7)
    ax.plot([0, x], [radius, y], color=GRAY, linewidth=1.2, linestyle="--")
    ax.plot([x, x, 0], [0, y, y], color=GRAY, linewidth=0.9,
            linestyle=(0, (2, 3)), zorder=0)
    ax.add_patch(Arc((0, 0), 0.35, 0.35, theta1=0, theta2=30,
                     color=ORANGE, linewidth=1.2))
    ax.text(0.19, 0.035, r"$\alpha$", fontsize=11)
    ax.text(0.215, 0.167, r"$L_d$", color=ORANGE, rotation=30, fontsize=11)
    ax.text(0.265, 0.51, r"$R$", color=GRAY, fontsize=11)
    ax.text(x, -0.045, r"$x_L$", ha="center", va="top", fontsize=11)
    ax.text(-0.025, y, r"$y_L$", ha="right", va="center", fontsize=11)
    ax.scatter([0], [0], s=28, color=INK, zorder=5)
    ax.text(-0.07, -0.10, "Robot", ha="right", fontsize=9.5)
    ax.scatter([0], [radius], marker="+", s=70, color=BLUE, linewidths=1.6)
    ax.text(-0.57, radius + 0.045, r"ICC $(0,R)$", color=BLUE, fontsize=10)
    ax.scatter([x], [y], s=42, color=ORANGE, edgecolor="white", linewidth=0.7, zorder=6)
    ax.text(0.43, 0.39, "Lookahead point", color=ORANGE, fontsize=9.5, ha="center",
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.2})

    notes = blank_ax(fig, [0.56, 0.21, 0.41, 0.70])
    for ypos, text, size, weight in [
        (0.96, "Teaching inputs", 10.5, "semibold"),
        (0.86, r"$L_d=0.60\ \mathrm{m},\quad \alpha=30^\circ$", 11, "normal"),
        (0.77, r"$v=0.20\ \mathrm{m/s}$", 11, "normal"),
        (0.64, "Circle constraint", 10.5, "semibold"),
        (0.54, r"$x_L^2+(y_L-R)^2=R^2$", 11, "normal"),
        (0.41, r"$R=L_d/(2\sin\alpha)=0.60\ \mathrm{m}$", 10.5, "normal"),
        (0.29, r"$\kappa=1/R=1.6667\ \mathrm{m^{-1}}$", 10.5, "normal"),
        (0.16, r"$\omega=v\kappa$", 11, "normal"),
        (0.06, r"$\omega=0.3333\ \mathrm{rad/s}$", 11, "normal"),
    ]:
        notes.text(0, ypos, text, ha="left", va="center", fontsize=size, fontweight=weight)
    fig.text(0.5, 0.13,
             r"$x_L=L_d\cos\alpha=0.5196\ \mathrm{m},\qquad y_L=L_d\sin\alpha=0.3000\ \mathrm{m}$",
             ha="center", fontsize=10.5)
    footer(fig, "Based on Macenski et al. (2023), Eqs. (3) and (7).\n"
                "Exact geometric teaching example; no measured path or robot motion.")
    return finish(fig, "pure_pursuit_geometry", {
        "kind": "exact analytical geometry",
        "inputs": {"lookahead_distance_m": ld, "alpha_deg": 30.0, "linear_velocity_m_s": v,
                   "initial_pose": [0.0, 0.0, 0.0], "frame": "x forward, y left, positive yaw counterclockwise"},
        "equations": ["x_L=L_d*cos(alpha)", "y_L=L_d*sin(alpha)",
                      "x_L^2+(y_L-R)^2=R^2", "R=L_d/(2*sin(alpha))",
                      "kappa=2*y_L/L_d^2=1/R", "omega=v*kappa"],
        "derived": {"x_L_m": x, "y_L_m": y, "R_m": radius,
                    "ICC_m": [0.0, radius], "curvature_m_inv": curvature, "omega_rad_s": omega},
        "sources": ["rpp"],
        "citation_keys": ["khang_rpp"],
        "caption": "Exact pure-pursuit geometry in the robot frame. The lookahead point lies on a circle tangent to the forward axis, with the lookahead distance forming its chord. For the stated teaching inputs, R=0.60 m, kappa=1.6667 m^-1, and omega=0.3333 rad/s. The drawing follows the cited geometry; it is not a recorded Aplus trajectory.",
        "scope": "No RPP speed-regulation heuristic, tracking dynamics, or collision-check result is implied.",
    })


def dynamic_window_example():
    vc, wc, av, aw, dt = 0.10, 0.20, 0.12, 0.60, 0.10
    dv, dw = av * dt, aw * dt
    vlo, vhi = vc - dv, vc + dv
    wlo, whi = wc - dw, wc + dw

    fig = new_figure(4.7, "Dynamic window: commands reachable in one update")
    ax = fig.add_axes([0.12, 0.40, 0.51, 0.49])
    ax.add_patch(Rectangle((vlo, wlo), 2*dv, 2*dw,
                           facecolor=PALE_BLUE, edgecolor=BLUE, linewidth=1.8))
    ax.plot([vc, vc], [wlo, whi], color=BLUE, alpha=0.4, linestyle=":", linewidth=1)
    ax.plot([vlo, vhi], [wc, wc], color=BLUE, alpha=0.4, linestyle=":", linewidth=1)
    ax.scatter([vc], [wc], color=INK, s=36, zorder=5)
    ax.annotate("Current state\n(0.10, 0.20)", (vc, wc), xytext=(0.083, 0.285),
                fontsize=9.5, ha="left", va="top",
                arrowprops={"arrowstyle": "->", "color": INK, "lw": 1})
    ax.set(xlim=(0.080, 0.120), ylim=(0.10, 0.30),
           xticks=[vlo, vc, vhi], yticks=[wlo, wc, whi],
           xlabel=r"Linear command $v$ (m/s)", ylabel=r"Angular command $\omega$ (rad/s)")
    ax.set_xticklabels(["0.088", "0.100", "0.112"])
    ax.set_yticklabels(["0.14", "0.20", "0.26"])
    ax.grid(color=GRAY, alpha=0.15, linewidth=0.6)
    notes = blank_ax(fig, [0.68, 0.40, 0.30, 0.49])
    lines = [
        (0.96, "Teaching inputs", 10.5, "semibold"),
        (0.83, r"$a_v=0.12\ \mathrm{m/s^2}$", 10.5, "normal"),
        (0.68, r"$a_\omega=0.60\ \mathrm{rad/s^2}$", 10.5, "normal"),
        (0.53, r"$f=10\ \mathrm{Hz}$", 10.5, "normal"),
        (0.40, r"$\Delta t=0.10\ \mathrm{s}$", 10.5, "normal"),
        (0.24, "Reach per axis", 10.5, "semibold"),
        (0.10, r"$\Delta v=0.012\ \mathrm{m/s}$", 10, "normal"),
        (-0.03, r"$\Delta\omega=0.060\ \mathrm{rad/s}$", 10, "normal"),
    ]
    for ypos, text, size, weight in lines:
        notes.text(0, ypos, text, fontsize=size, va="center", fontweight=weight)
    fig.text(0.5, 0.23, r"$v\in[v_c-a_v\Delta t,\ v_c+a_v\Delta t]=[0.088,\ 0.112]\ \mathrm{m/s}$",
             ha="center", fontsize=10.5)
    fig.text(0.5, 0.17, r"$\omega\in[\omega_c-a_\omega\Delta t,\ \omega_c+a_\omega\Delta t]=[0.14,\ 0.26]\ \mathrm{rad/s}$",
             ha="center", fontsize=10.5)
    fig.text(0.5, 0.105, "Shading shows acceleration reachability; obstacle admissibility is checked separately.",
             ha="center", fontsize=9.2)
    footer(fig, "Based on Fox, Burgard and Thrun (1997), dynamic-window construction.\n"
                "Declared teaching values, not Robot Aplus parameters or a ROS execution.")
    return finish(fig, "dynamic_window_example", {
        "kind": "one-update acceleration reachability",
        "inputs": {"v_current_m_s": vc, "omega_current_rad_s": wc,
                   "linear_acceleration_m_s2": av, "angular_acceleration_rad_s2": aw,
                   "update_period_s": dt, "update_frequency_hz": 1 / dt,
                   "origin_of_numbers": "Explicit ROS2_Kan teaching example requested for this revision"},
        "equations": ["V_d=[v_c-a_v*dt,v_c+a_v*dt] x [omega_c-a_omega*dt,omega_c+a_omega*dt]"],
        "derived": {"delta_v_m_s": dv, "delta_omega_rad_s": dw,
                    "v_interval_m_s": [vlo, vhi], "omega_interval_rad_s": [wlo, whi]},
        "sources": ["dwa"],
        "citation_keys": ["khang_dwa"],
        "caption": "One-update dynamic window for the stated teaching state and symmetric acceleration bounds. At a 10 Hz update rate, reachable linear commands lie in [0.088,0.112] m/s and angular commands in [0.14,0.26] rad/s. The rectangle represents acceleration reachability only; actuator limits and collision or stopping admissibility impose additional restrictions.",
        "scope": "This is the classical short-interval DWA concept, not a depiction of Aplus DWB's configured StandardTrajectoryGenerator window.",
    })


def rollout_xy(v, w, t):
    t = np.asarray(t, dtype=float)
    if abs(w) < 1e-14:
        return np.column_stack((v*t, np.zeros_like(t)))
    return np.column_stack((v/w*np.sin(w*t), v/w*(1-np.cos(w*t))))


def exact_arc_clearance(v, w, horizon, obstacle, expanded_radius):
    """Exact extrema of squared point-to-center distance on the finite arc."""
    ox, oy = obstacle
    if abs(w) < 1e-14:
        times = [0.0, horizon, float(np.clip(ox / v, 0, horizon))]
    else:
        radius = v / w
        lo, hi = sorted((0.0, w * horizon))
        angle0 = math.atan2(ox, radius - oy)
        k_lo = math.floor((lo - angle0) / math.pi) - 1
        k_hi = math.ceil((hi - angle0) / math.pi) + 1
        angles = [0.0, w * horizon]
        angles += [angle0 + k*math.pi for k in range(k_lo, k_hi+1)
                   if lo <= angle0 + k*math.pi <= hi]
        times = [angle / w for angle in angles]
    points = rollout_xy(v, w, times)
    distance = np.linalg.norm(points - np.asarray(obstacle), axis=1)
    j = int(np.argmin(distance))
    clearance = float(distance[j] - expanded_radius)
    return {"minimum_center_distance_m": float(distance[j]),
            "minimum_surface_clearance_m": clearance,
            "time_of_minimum_s": float(times[j]),
            "geometrically_clear": bool(clearance > 0)}


def dwb_rollout_principle():
    v, horizon, r_robot, r_obs = 0.25, 3.0, 0.12, 0.15
    obstacle = (0.65, 0.0)
    radius = r_robot + r_obs
    omegas = [-0.60, -0.30, 0.0, 0.30, 0.60]
    samples = np.linspace(0, horizon, 601)
    checks = {w: exact_arc_clearance(v, w, horizon, obstacle, radius) for w in omegas}
    assert [w for w in omegas if checks[w]["geometrically_clear"]] == [-0.60, 0.60]

    fig = new_figure(5.25, "Sampled rollouts: geometry before critic scoring")
    ax = fig.add_axes([0.08, 0.40, 0.53, 0.50])
    ax.set(xlim=(-0.18, 1.02), ylim=(-0.65, 0.65), aspect="equal",
           xlabel="Forward position x (m)", ylabel="Lateral position y (m)",
           xticks=[0, 0.4, 0.8], yticks=[-0.5, 0, 0.5])
    ax.set_title("Analytical candidate arcs", fontsize=10.5, pad=6)
    ax.add_patch(Circle(obstacle, radius, facecolor=PALE_ORANGE, edgecolor=ORANGE,
                        linestyle=(0, (4, 3)), linewidth=1.2, zorder=0))
    ax.add_patch(Circle(obstacle, r_obs, facecolor=GRAY, edgecolor=INK,
                        linewidth=0.7, zorder=1))
    ax.add_patch(Circle((0, 0), r_robot, facecolor=PALE_BLUE, edgecolor=BLUE,
                        linewidth=1.2, zorder=3))
    for w in omegas:
        xy = rollout_xy(v, w, samples)
        clear = checks[w]["geometrically_clear"]
        color, style = (TEAL, "-") if clear else (RED, "--")
        ax.plot(xy[:, 0], xy[:, 1], color=color, linestyle=style, linewidth=1.55, zorder=4)
        ax.scatter(*xy[-1], s=13, color=color, zorder=5)
        label = "0" if w == 0 else f"{w:+.2f}"
        dx, dy = (0.045, 0.025) if w >= 0 else (0.045, -0.025)
        ax.text(*(xy[-1] + [dx, dy]), label, color=color, fontsize=9.2, va="center")
    arrow(ax, (0, 0), (0.16, 0), color=INK, lw=1.4)
    ax.scatter([0], [0], s=14, color=INK, zorder=6)
    ax.text(-0.12, -0.21, "Robot disc", fontsize=9.2, ha="left")
    ax.text(obstacle[0], obstacle[1], "O", color="white", ha="center", va="center",
            fontsize=10.5, fontweight="semibold", zorder=7)
    ax.grid(alpha=0.12, linewidth=0.6)
    notes = blank_ax(fig, [0.66, 0.33, 0.32, 0.57])
    text_rows = [
        (0.98, "Teaching geometry", 10.5, "semibold"),
        (0.87, r"$v=0.25\ \mathrm{m/s},\ T=3\ \mathrm{s}$", 10, "normal"),
        (0.75, r"$r=0.12\ \mathrm{m},\ r_o=0.15\ \mathrm{m}$", 10, "normal"),
        (0.63, r"$O=(0.65,0)\ \mathrm{m}$", 10, "normal"),
        (0.51, r"$r+r_o=0.27\ \mathrm{m}$", 10.5, "normal"),
        (0.37, r"$x(t)=\frac{v}{\omega}\sin(\omega t)$", 11, "normal"),
        (0.23, r"$y(t)=\frac{v}{\omega}[1-\cos(\omega t)]$", 10.5, "normal"),
        (0.09, r"$\omega=0:\ (x,y)=(vt,0)$", 10, "normal"),
    ]
    for ypos, text, size, weight in text_rows:
        notes.text(0, ypos, text, fontsize=size, va="center", fontweight=weight)
    fig.legend(handles=[
        Line2D([], [], color=TEAL, lw=1.8, label="Clear for this geometry"),
        Line2D([], [], color=RED, lw=1.8, linestyle="--", label="Intersects expanded obstacle"),
    ], loc="center", bbox_to_anchor=(0.5, 0.287), ncol=2, frameon=False, fontsize=9)
    loop = blank_ax(fig, [0.04, 0.10, 0.92, 0.14])
    labels = ["Sample\n" + r"$(v,\omega)$", "Predict +\ncheck geometry",
              "Score valid\nrollouts", "Choose\ncommand"]
    for x, text in zip([0.0, 0.26, 0.52, 0.78], labels):
        flow_box(loop, (x+0.008, 0.37), 0.20, 0.55, text, size=9)
    for x in [0.21, 0.47, 0.73]:
        arrow(loop, (x, 0.645), (x+0.055, 0.645))
    path = MplPath([(0.89, 0.36), (0.89, 0.08), (0.11, 0.08), (0.11, 0.36)],
                   [MplPath.MOVETO, MplPath.LINETO, MplPath.LINETO, MplPath.LINETO])
    loop.add_patch(FancyArrowPatch(path=path, arrowstyle="-|>", mutation_scale=9,
                                  color=GRAY, linewidth=1))
    loop.text(0.5, 0.15, "Next state / next control cycle", ha="center", fontsize=9)
    footer(fig, "Based on Nav2 DWB (Jazzy 362ed55e). End labels give angular velocity in rad/s.\n"
                "Analytical disc-geometry example; no critic ranking or ROS result is assigned.")
    return finish(fig, "dwb_rollout_principle", {
        "kind": "analytical constant-command rollouts and exact disc collision classification",
        "inputs": {"initial_pose": [0.0, 0.0, 0.0], "linear_velocity_m_s": v,
                   "angular_velocities_rad_s": omegas, "horizon_s": horizon,
                   "robot_disc_radius_m": r_robot, "obstacle_center_m": list(obstacle),
                   "obstacle_disc_radius_m": r_obs, "expanded_obstacle_radius_m": radius,
                   "origin_of_numbers": "Author-selected teaching geometry, not Aplus footprint or measurements"},
        "equations": [
            "x(t)=v/omega*sin(omega*t), y(t)=v/omega*(1-cos(omega*t)) for omega!=0",
            "x(t)=v*t, y(t)=0 for omega=0",
            "clear iff min_{t in [0,T]} ||p(t)-O|| > r_robot+r_obstacle",
            "stationary distance angles satisfy (v/omega-O_y)*sin(theta)-O_x*cos(theta)=0",
        ],
        "derived": {
            "candidates": [{"omega_rad_s": w, "endpoint_m": rollout_xy(v, w, [horizon])[0].tolist(),
                            **checks[w]} for w in omegas],
            "collision_check": "Analytic extrema at endpoints and all stationary angles on the finite arc; not sample-only checking",
            "drawn_samples_per_arc": len(samples),
            "selected_best_rollout": None,
        },
        "sources": ["dwb_generator", "dwb_core", "dwa"],
        "citation_keys": ["khang_dwb_generator", "khang_dwb_critics"],
        "caption": "Constant-command unicycle rollouts illustrate the sampling, geometry-checking and critic-scoring principle. A disc robot of radius 0.12 m is tested against a disc obstacle of radius 0.15 m at (0.65,0) m over a 3 s horizon. The obstacle is expanded by the robot radius. Exact finite-arc distance calculations label two candidates clear and three intersecting; no critic costs, ranking, or selected best trajectory are assigned.",
        "scope": "Geometric clearance within this finite horizon is not stopping admissibility, dynamic feasibility, or real-robot safety. Actual DWB StandardTrajectoryGenerator handles acceleration and discretization; these constant-speed arcs are an explanatory special case.",
    })


def mppi_receding_horizon():
    costs = np.array([1.0, 2.0, 3.0])
    temperature = 1.0
    controls = np.array([[0.20, 0.10], [0.15, 0.30], [0.10, -0.10]])
    exponents = np.exp(-(costs - costs.min()) / temperature)
    weights = exponents / exponents.sum()
    control = weights @ controls
    assert np.isclose(weights.sum(), 1.0)

    fig = new_figure(5.65, "MPPI: weighted updates in a receding horizon")
    flow = blank_ax(fig, [0.035, 0.54, 0.93, 0.35])
    w, h = 0.26, 0.28
    x0, x1, x2 = 0.04, 0.37, 0.70
    ytop, ybot = 0.66, 0.08
    nodes = [
        ((x0, ytop), "1  Sample\n" + r"$\widetilde U_i=U+\epsilon_i$"),
        ((x1, ytop), "2  Predict\ncandidate states"),
        ((x2, ytop), "3  Score\n" + r"trajectory cost $S_i$"),
        ((x2, ybot), "4  Weight + update\n" + r"$U^+=\sum_i\rho_i\widetilde U_i$"),
        ((x1, ybot), "5  Apply first\n" + r"command $u_0^+$"),
        ((x0, ybot), "6  Shift horizon\nupdate state"),
    ]
    for pos, text in nodes:
        flow_box(flow, pos, w, h, text, size=9.5)
    arrow(flow, (x0+w+0.01, ytop+h/2), (x1-0.01, ytop+h/2))
    arrow(flow, (x1+w+0.01, ytop+h/2), (x2-0.01, ytop+h/2))
    arrow(flow, (x2+w/2, ytop-0.01), (x2+w/2, ybot+h+0.01))
    arrow(flow, (x2-0.01, ybot+h/2), (x1+w+0.01, ybot+h/2))
    arrow(flow, (x1-0.01, ybot+h/2), (x0+w+0.01, ybot+h/2))
    arrow(flow, (x0+w/2, ybot+h+0.01), (x0+w/2, ytop-0.01))
    flow.text(x0+w/2-0.018, 0.51, "repeat", ha="right", va="center", fontsize=9)

    fig.text(0.5, 0.48,
             r"$\rho_i=\frac{\exp[-(S_i-S_{\min})/\lambda]}{\sum_j\exp[-(S_j-S_{\min})/\lambda]},\qquad \lambda=1$",
             ha="center", va="center", fontsize=12)
    table_ax = blank_ax(fig, [0.05, 0.235, 0.90, 0.185])
    rows = [[str(i+1), f"{costs[i]:.0f}", f"{weights[i]:.4f}",
             f"{controls[i,0]:.2f}", f"{controls[i,1]:+.2f}"] for i in range(3)]
    table = table_ax.table(
        cellText=rows,
        colLabels=["Sample", r"Cost $S_i$", r"Weight $\rho_i$", r"$v_{i,0}$ (m/s)", r"$\omega_{i,0}$ (rad/s)"],
        colWidths=[0.13, 0.16, 0.20, 0.24, 0.27],
        loc="center", cellLoc="center", bbox=[0, 0, 1, 1])
    table.auto_set_font_size(False)
    table.set_fontsize(9.5)
    for (row, col), cell in table.get_celld().items():
        cell.set_edgecolor("#CFD9DF")
        cell.set_linewidth(0.6)
        cell.set_facecolor(PALE_BLUE if row == 0 else "white")
        if row == 0:
            cell.set_text_props(fontweight="semibold")
        elif col == 2:
            cell.set_text_props(color=TEAL)
    fig.text(0.5, 0.172,
             r"$\sum_i\rho_i=1,\qquad u_0^+=(0.1788\ \mathrm{m/s},\ 0.1309\ \mathrm{rad/s})$",
             ha="center", fontsize=11)
    fig.text(0.5, 0.115, "Apply the first command, shift the sequence, and optimize again from the updated state.",
             ha="center", fontsize=9.2)
    footer(fig, "Based on Williams et al. (2018) and Nav2 MPPI (Jazzy 362ed55e).\n"
                "Assigned teaching costs and commands; Nav2 also applies constraints and filtering.")
    return finish(fig, "mppi_receding_horizon", {
        "kind": "conceptual control loop and exact softmax arithmetic",
        "inputs": {"costs_S": costs.tolist(), "temperature_lambda": temperature,
                   "first_candidate_controls_v_m_s_omega_rad_s": controls.tolist(),
                   "origin_of_numbers": "Explicit teaching costs and controls, not sampled ROS trajectories"},
        "equations": ["rho_i=exp(-(S_i-min(S))/lambda)/sum_j exp(-(S_j-min(S))/lambda)",
                      "U_plus=sum_i rho_i*U_tilde_i",
                      "u_first_plus=sum_i rho_i*u_tilde_i_first"],
        "derived": {"unnormalized_relative_weights": exponents.tolist(),
                    "normalized_weights": weights.tolist(), "sum_weights": float(weights.sum()),
                    "first_updated_control_v_m_s_omega_rad_s": control.tolist()},
        "sources": ["mppi_paper", "mppi_source"],
        "citation_keys": ["khang_mppi", "khang_mppi_impl"],
        "caption": "The central MPPI cycle samples control sequences, predicts states, evaluates costs, and forms a softmax-weighted control update before applying the first command and advancing the horizon. The assigned costs (1,2,3) at lambda=1 yield weights (0.6652,0.2447,0.0900); the stated candidate first commands produce (0.1788 m/s,0.1309 rad/s). This is an arithmetic teaching example, not a controller benchmark.",
        "scope": "Diagram shows the central weighted update and receding-horizon concept. Full Nav2 MPPI adds control costs, acceleration and velocity constraints, filtering, and timing-dependent sequence handling. No complete sampled rollout or optimized real trajectory is asserted.",
    })


def velocity_smoothing_principle():
    v0, target, accel, dt = 0.10, 0.25, 0.25, 0.05
    increment = accel * dt
    updates = int(round((target-v0)/increment))
    values = [v0]
    for _ in range(updates):
        values.append(values[-1] + min(target - values[-1], increment))
    values = np.asarray(values)
    times = np.arange(updates+1) * dt
    assert updates == 12 and np.isclose(values[-1], target)
    assert np.all(np.diff(values) <= increment + 1e-12)

    fig = new_figure(4.35, "Velocity smoothing: a discrete command ramp")
    ax = fig.add_axes([0.12, 0.40, 0.83, 0.45])
    ax.plot([0, 0.76], [target, target], color=ORANGE, linestyle="--", linewidth=1.3,
            label="Target command")
    ax.step(np.r_[times, 0.76], np.r_[values, target], where="post",
            color=BLUE, linewidth=1.7, label="Smoothed command")
    ax.scatter(times, values, color=BLUE, s=17, zorder=4)
    ax.annotate(r"$k=0,\ v_0=0.10$", (0, v0), xytext=(0.035, 0.180),
                fontsize=10, arrowprops={"arrowstyle": "->", "color": GRAY, "lw": 1})
    ax.annotate("12 updates\n0.60 s", (times[-1], target), xytext=(0.625, 0.195),
                fontsize=10, ha="left",
                arrowprops={"arrowstyle": "->", "color": INK, "lw": 1})
    ax.set(xlim=(-0.015, 0.79), ylim=(0.085, 0.279),
           xticks=[0, 0.2, 0.4, 0.6], yticks=[0.10, 0.15, 0.20, 0.25],
           xlabel="Time since target change (s)", ylabel="Velocity command (m/s)")
    ax.grid(alpha=0.17, linewidth=0.6)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.01), ncol=2,
              borderaxespad=0, frameon=False, fontsize=9.5)
    fig.text(0.5, 0.225,
             r"$v_{k+1}=v_k+\min(v_{\mathrm{target}}-v_k,\ a_v\Delta t_s)$",
             ha="center", fontsize=11.5)
    fig.text(0.5, 0.145,
             r"$a_v=0.25\ \mathrm{m/s^2},\quad \Delta t_s=0.05\ \mathrm{s},\quad \Delta v=0.0125\ \mathrm{m/s}$",
             ha="center", fontsize=10.5)
    footer(fig, "Based on Nav2 Velocity Smoother (Jazzy 362ed55e), acceleration constraints.\n"
                "Scalar command-model example; the curve is not measured robot velocity.")
    return finish(fig, "velocity_smoothing_principle", {
        "kind": "analytical discrete scalar command sequence",
        "inputs": {"initial_command_m_s": v0, "target_command_m_s": target,
                   "acceleration_limit_m_s2": accel, "update_period_s": dt,
                   "update_frequency_hz": 1/dt, "eta": 1.0,
                   "initial_sample_index": 0,
                   "origin_of_numbers": "Explicit teaching example for this revision"},
        "equations": ["v_(k+1)=v_k+min(v_target-v_k,a_v*dt_s) for this increasing positive target",
                      "N=(v_target-v_0)/(a_v*dt_s)=12", "T=N*dt_s=0.60 s"],
        "derived": {"per_update_increment_m_s": increment, "updates_to_target": updates,
                    "time_to_target_s": float(times[-1]),
                    "sample_times_s": times.tolist(), "sample_commands_m_s": values.tolist(),
                    "display_hold_after_last_update_s": 0.76},
        "sources": ["smoother"],
        "citation_keys": ["khang_smoother"],
        "caption": "Analytical command ramp for a target change from 0.10 to 0.25 m/s with acceleration bound 0.25 m/s^2 and update period 0.05 s. Starting from k=0 at the initial command, each update adds at most 0.0125 m/s; update 12 reaches the target at 0.60 s. Steps show a held discrete command, not measured robot motion.",
        "scope": "Positive rising target, ideal scalar rate limiter, eta=1 and no delays. Motor dynamics, closed-loop odometry feedback, transport latency, and braking behavior are outside this example.",
    })


def main():
    records = {}
    for func in [pure_pursuit_geometry, dynamic_window_example, dwb_rollout_principle,
                 mppi_receding_horizon, velocity_smoothing_principle]:
        records[func.__name__] = func()
    provenance = {
        "schema_version": 1,
        "purpose": "Mathematical instructional diagrams for the English local-control chapter",
        "original_drawings": True,
        "experimental_or_benchmark_data": False,
        "attribution": "Original drawings from the cited equations and algorithms; no source figure is copied.",
        "source_commit_for_nav2": NAV2_COMMIT,
        "script": "scripts/generate_controller_diagrams.py",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "rendering": {"width_in": WIDTH_IN, "png_dpi": 300,
                      "matplotlib_version": matplotlib.__version__,
                      "numpy_version": np.__version__,
                      "pdf": "vector with embedded TrueType fonts",
                      "font_note": "All base labels use at least 9 pt; mathematical indices follow standard typesetting."},
        "sources": SOURCES,
        "figures": records,
    }
    (OUT / "controller_diagrams_provenance.json").write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({name: rec["derived"] for name, rec in records.items()}, indent=2))


if __name__ == "__main__":
    main()
