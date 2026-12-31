"""Generate W03 vector analysis previews from the frozen summary (v1.0.0)."""
from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.lines import Line2D
import numpy as np

HERE = Path(__file__).resolve().parent
FIGURES = HERE.parent / "figures"
DATA = json.loads((HERE / "gaze_final.json").read_text())
assert DATA["status"] == "final_synthetic_simulation"
PRIMARY = {
    (s["sigma"], s["drift"], s["missing"], s["prevalence"]): row
    for row in DATA["cells"].values() if row["family"] == "primary"
    for s in [row["scenario"]]
}
assert len(PRIMARY) == 54

plt.rcParams.update({
    "font.family": "DejaVu Serif", "font.size": 9,
    "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.linewidth": 0.6, "pdf.fonttype": 42,
})
META = {"CreationDate": None, "ModDate": None, "Creator": f"Matplotlib {matplotlib.__version__}"}


def cost_map():
    rows = [(sigma, drift) for sigma in (0.02, 0.08, 0.16) for drift in (-0.10, 0.0, 0.10)]
    cols = [(drop, prevalence) for drop in (0.0, 0.2) for prevalence in (0.2, 0.5, 0.8)]
    values = np.array([
        [100 * PRIMARY[s, d, m, p]["primary_and_sensitivity"]["1.0"]["delta"]
         for m, p in cols] for s, d in rows
    ])
    fig, ax = plt.subplots(figsize=(6.3, 4.7), layout="constrained")
    # Keep zero at white; use distinct halves and explicit numerical labels.
    limit = max(abs(values.min()), abs(values.max()))
    norm = TwoSlopeNorm(vmin=-limit, vcenter=0, vmax=limit)
    mesh = ax.pcolormesh(np.arange(len(cols)+1)-0.5, np.arange(len(rows)+1)-0.5,
                         values, cmap="RdBu_r", norm=norm, shading="flat")
    ax.set_aspect("auto")
    cbar = fig.colorbar(mesh, ax=ax, shrink=0.92, pad=0.02)
    cbar.set_label("C0 − B at λ = 1 (percentage points)")
    cbar.solids.set_rasterized(False)
    ax.set_xticks(range(len(cols)), [f"{p:.1f}" for _, p in cols])
    ax.set_yticks(range(len(rows)), [f"{s:.2f} / {d:+.2f}" for s, d in rows])
    ax.set_xlabel("Hypothetical prevalence of need")
    ax.set_ylabel("Noise σ / drift (screen-width units)")
    ax.tick_params(length=0)
    ax.axvline(2.5, color="0.15", lw=1.2)
    for y in (2.5, 5.5):
        ax.axhline(y, color="0.25", lw=0.8)
    top = ax.secondary_xaxis("top")
    top.set_xticks([1, 4], ["Dropout 0%", "Dropout 20%"])
    top.tick_params(length=0, pad=6)
    for y, row in enumerate(values):
        for x, v in enumerate(row):
            text_color = "white" if abs(v) > limit*0.55 else "black"
            label = f"{v:+.2f}" if v != 0 else "0.00"
            ax.text(x, y, label, ha="center", va="center", fontsize=8, color=text_color)
    ax.set_ylim(len(rows)-0.5, -0.5)
    fig.savefig(FIGURES/"gaze_cost_map.pdf", metadata=META)
    plt.close(fig)


def tradeoff():
    fig, ax = plt.subplots(figsize=(5.2, 3.9), layout="constrained")
    colors = ("#1b7837", "#225ea8", "#762a83")
    marks = ("o", "s", "^")
    styles = ("-", "--", ":")
    for p, color, style in zip((0.2, 0.5, 0.8), colors, styles):
        data = PRIMARY[0.08, 0.0, 0.2, p]
        coords = [(100*data["policies"][name]["fp"]/data["opportunities"],
                   100*data["policies"][name]["fn"]/data["opportunities"])
                  for name in ("B", "C0", "C1_diagnostic")]
        ax.plot(*zip(*coords), color=color, linestyle=style, lw=0.8, alpha=0.9)
        for (x,y), mark in zip(coords, marks):
            ax.scatter(x, y, s=35, marker=mark, edgecolor=color, facecolor="white", linewidth=1.1, zorder=3)
    leg1 = ax.legend(handles=[
        Line2D([0],[0], color=c, lw=1, linestyle=style, label=f"p = {p:.1f}")
        for p,c,style in zip((0.2,0.5,0.8),colors,styles)
    ], title="Need prevalence", loc="upper right", frameon=False, fontsize=8, title_fontsize=8)
    ax.add_artist(leg1)
    ax.legend(handles=[
        Line2D([0],[0], color="black", marker=m, markerfacecolor="white", linestyle="None", label=label)
        for m,label in zip(marks, ("B: reactive", "C0: missing-only", "C1: geometric"))
    ], loc="lower left", bbox_to_anchor=(0.02, 0.02), frameon=False, fontsize=8)
    ax.set_xlabel("Unnecessary prompts / opportunities (%)")
    ax.set_ylabel("Missed useful prompts / opportunities (%)")
    ax.grid(alpha=0.18, linewidth=0.5)
    ax.set_xlim(left=0)
    ax.set_ylim(bottom=0)
    fig.savefig(FIGURES/"gaze_fp_fn_tradeoff.pdf", metadata=META)
    plt.close(fig)


if __name__ == "__main__":
    FIGURES.mkdir(exist_ok=True)
    cost_map()
    tradeoff()
