# -*- coding: utf-8 -*-
"""W58: redraw paper-2 Figure 1 with real county-boundary polygons.
(a) Zhoukou county map from geoBoundaries CHN ADM3: study counties filled
green (primary coverage screen passed in all three years) or red (failed),
dark outlines, neighbour counties in light grey for context, north arrow and
scale bar. (b) coverage-ratio bars by county-year (unchanged logic).
Replaces the interim centroid-dot version Figure1_zhoukou_map.png."""
import os, json
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, FancyArrow
from shapely.geometry import shape

ROOT = r"D:\2026-SP"; REP = os.path.join(ROOT, "Outputs", "reports")
OUT = os.path.join(ROOT, "ManageFiles", "Submission_package_PYC", "Figures")
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
                     "font.size": 7.5, "axes.labelsize": 8, "axes.titlesize": 8.5,
                     "xtick.labelsize": 6.8, "ytick.labelsize": 6.8, "legend.fontsize": 6.6,
                     "axes.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42, "figure.dpi": 300, "savefig.dpi": 600})
GREEN, RED, GREY = "#009E73", "#D55E00", "#B0B0B0"
MM = 1 / 25.4

cov = pd.read_csv(os.path.join(REP, "w53_zhoukou_coverage.csv"))
gj = json.load(open(os.path.join(ROOT, "Data", "external", "ncp_yield_pairing", "download",
                                 "geoBoundaries-CHN-ADM3.geojson"), encoding="utf-8"))
PIN = {"扶沟": "Fugou", "西华": "Xihua", "商水": "Shangshui", "沈丘": "Shenqiu",
       "郸城": "Dancheng", "太康": "Taikang", "鹿邑": "Luyi", "项城": "Xiangcheng"}
id2zh = {r.shape_id: r.county for r in cov.drop_duplicates("county").itertuples()}
pass_all = cov.groupby("county").pass_primary.all()

geoms = {}
for f in gj["features"]:
    g = shape(f["geometry"])
    geoms[f["properties"].get("shapeID")] = g

# context = ADM3 units intersecting the study bbox expanded by 0.30 deg
study = [geoms[s] for s in id2zh if s in geoms]
x0 = min(g.bounds[0] for g in study) - 0.30; x1 = max(g.bounds[2] for g in study) + 0.30
y0 = min(g.bounds[1] for g in study) - 0.30; y1 = max(g.bounds[3] for g in study) + 0.30
context = []
for sid, g in geoms.items():
    if sid in id2zh: continue
    gx0, gy0, gx1, gy1 = g.bounds
    if gx1 > x0 and gx0 < x1 and gy1 > y0 and gy0 < y1:
        context.append((sid, g))

fig, axes = plt.subplots(1, 2, figsize=(183 * MM, 80 * MM), gridspec_kw={"width_ratios": [1, 1.25]})
ax = axes[0]
for sid, g in context:                      # neighbour counties: grey outline, no fill
    polys = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
    for poly in polys:
        pts = np.array(poly.exterior.coords)
        ax.plot(pts[:, 0], pts[:, 1], color=GREY, lw=0.45, zorder=1)
for sid, zh in id2zh.items():               # study counties: fill + dark outline
    if sid not in geoms: continue
    g = geoms[sid]
    col = GREEN if pass_all[zh] else RED
    polys = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]
    for poly in polys:
        pts = np.array(poly.exterior.coords)
        ax.fill(pts[:, 0], pts[:, 1], color=col, alpha=0.30, zorder=2, lw=0)
        ax.plot(pts[:, 0], pts[:, 1], color=col, lw=1.0, zorder=3)
    rp = g.representative_point()
    dx, dy = {"项城": (0.0, -0.05), "沈丘": (0.10, 0.05), "鹿邑": (0.0, 0.02)}.get(zh, (0.0, 0.0))
    ax.text(rp.x + dx, rp.y + dy, PIN[zh], ha="center", va="center", fontsize=6.2, zorder=5,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
ax.set_aspect(1 / np.cos(np.radians(33.7)))
ax.set_xlabel("Longitude (E)"); ax.set_ylabel("Latitude (N)")
ax.set_title("(a) Zhoukou counties (green: primary screen passed)", loc="left", fontweight="bold", fontsize=8)
ax.legend(handles=[Patch(fc=GREEN, alpha=0.30, ec=GREEN, lw=1.0, label="passed primary screen (all 3 yr)"),
                   Patch(fc=RED, alpha=0.30, ec=RED, lw=1.0, label="failed screen"),
                   Patch(fc="white", ec=GREY, lw=0.6, label="neighbour county")],
          loc="lower left", frameon=False, fontsize=5.8, handlelength=1.4, borderpad=0.2)
# north arrow (top right, inside axes)
ax.annotate("N", xy=(0.965, 0.965), xytext=(0.965, 0.86), xycoords="axes fraction",
            ha="center", va="center", fontsize=7, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color="black", lw=1.0))
# scale bar: 20 km at 33.7 N
km20 = 20.0 / (111.32 * np.cos(np.radians(33.7)))
sx = x1 - 0.16 - km20; sy = y0 + 0.10
ax.plot([sx, sx + km20], [sy, sy], color="black", lw=1.6, zorder=5)
ax.plot([sx, sx], [sy - 0.012, sy + 0.012], color="black", lw=0.8, zorder=5)
ax.plot([sx + km20, sx + km20], [sy - 0.012, sy + 0.012], color="black", lw=0.8, zorder=5)
ax.text(sx + km20 / 2, sy + 0.03, "20 km", ha="center", fontsize=5.8, zorder=5)

ax = axes[1]
d = cov.sort_values(["county", "harvest_year"]).reset_index(drop=True)
AB = {"Shangshui": "ShS", "Shenqiu": "ShQ"}
labels = [f"{AB.get(PIN[r.county], PIN[r.county][:3])}-{str(r.harvest_year)[2:]}" for r in d.itertuples()]
cols = [GREEN if p else RED for p in d.pass_primary]
ax.bar(range(len(d)), d.area_ratio_rs_over_stats, color=cols, width=0.72)
ax.axhline(2 / 3, color=GREY, ls=":", lw=0.8)
ax.axhline(1.0, color="#444444", lw=0.8)
ax.axhline(1.5, color=GREY, ls=":", lw=0.8)
ax.set_xticks(range(len(d))); ax.set_xticklabels(labels, rotation=60, ha="right", fontsize=6)
ax.set_ylabel("Positive satellite area / yearbook sown area")
ax.set_ylim(0, 1.9)
ax.set_title("(b) Coverage ratio by county-year", loc="left", fontweight="bold", fontsize=8)
ax.text(len(d) - 0.6, 1.545, "upper limit 1.5", fontsize=6, color="#555555", ha="right", zorder=6,
        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
ax.text(len(d) - 0.6, 0.705, "lower limit 2/3", fontsize=6, color="#555555", ha="right", zorder=6,
        bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(OUT, f"Figure1_zhoukou_map.{ext}"), bbox_inches="tight")
plt.close(fig)

n_pass = int(pass_all.sum())
print(f"Figure 1 rebuilt: {len(id2zh)} study counties ({n_pass} pass, {len(id2zh) - n_pass} fail), "
      f"{len(context)} neighbour counties drawn")
