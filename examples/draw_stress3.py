
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

fig = plt.figure(figsize=(13, 6.5))
gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1], wspace=0.05)

# ============ 左：梁 + 切面位置 ============
ax = fig.add_subplot(gs[0, 0])
L = 4.0
ax.plot([0, L], [0, 0], lw=9, color="#8fa3bf", solid_capstyle="butt")

# 均布载荷箭头
for xx in np.linspace(0.15, L - 0.15, 11):
    ax.annotate("", xy=(xx, 0.06), xytext=(xx, 0.62),
                arrowprops=dict(arrowstyle="-|>", lw=1.1, color="#c0392b"))
ax.plot([0, L], [0.66, 0.66], color="#c0392b", lw=2)
ax.text(L/2, 0.80, "均布载荷 q", ha="center", fontsize=11, color="#c0392b")

# 支座
for xx, mk in [(0, "^"), (L, "^")]:
    ax.plot(xx, -0.12, marker=mk, ms=13, color="#1f3864")
ax.text(0, -0.40, "A", ha="center", fontsize=11)
ax.text(L, -0.40, "B", ha="center", fontsize=11)

# 切面
ax.plot([L/2, L/2], [-0.25, 0.30], color="#c0392b", lw=2.2, ls="--")
ax.annotate("在此切开", xy=(L/2, 0.28), xytext=(L/2 + 0.55, 0.42),
            fontsize=11, color="#c0392b",
            arrowprops=dict(arrowstyle="->", color="#c0392b"))
ax.text(L/2, -0.55, "x = L/2", ha="center", fontsize=10, color="#c0392b")

ax.set_xlim(-0.5, L + 0.6)
ax.set_ylim(-0.8, 1.05)
ax.axis("off")
ax.set_title("① 一根受弯的梁，在跨中切一刀", fontsize=12)

# ============ 右：放大截面 + 应力 ============
ax2 = fig.add_subplot(gs[0, 1])
b, h = 1.0, 2.4
ax2.add_patch(Rectangle((0, 0), b, h, facecolor="#eef2f8", edgecolor="#1f3864", lw=2.2))

ax2.axhline(h/2, color="#1f3864", lw=1.4, ls="--")

s = 0.95
ax2.add_patch(Polygon([[b, h], [b - s, h], [b, h/2]], closed=True,
                      facecolor="#c0392b", alpha=0.32, edgecolor="#c0392b", lw=1.2))
ax2.add_patch(Polygon([[b, 0], [b + s, 0], [b, h/2]], closed=True,
                      facecolor="#2e7d32", alpha=0.30, edgecolor="#2e7d32", lw=1.2))

ax2.plot([-0.18, b + s + 0.35], [h, h], color="#c0392b", lw=0.9, ls=":")
ax2.plot([-0.18, b + s + 0.35], [h/2, h/2], color="#1f3864", lw=0.9, ls=":")
ax2.plot([-0.18, b + s + 0.35], [0, 0], color="#2e7d32", lw=0.9, ls=":")

ax2.text(-0.25, h, "上缘", ha="right", va="center", fontsize=11.5, color="#c0392b", fontweight="bold")
ax2.text(-0.25, h/2, "中性轴", ha="right", va="center", fontsize=11.5, color="#1f3864", fontweight="bold")
ax2.text(-0.25, 0, "下缘", ha="right", va="center", fontsize=11.5, color="#2e7d32", fontweight="bold")

ax2.text(b - s/2, h + 0.16, "−σ_max\n（压）", ha="center", fontsize=10, color="#c0392b")
ax2.text(b + s/2, -0.30, "+σ_max\n（拉）", ha="center", fontsize=10, color="#2e7d32")
ax2.text(b + 0.06, h/2 + 0.16, "0", ha="left", fontsize=11, color="#1f3864", fontweight="bold")

ax2.annotate("", xy=(-0.95, 0), xytext=(-0.95, h), arrowprops=dict(arrowstyle="<->", lw=1.1))
ax2.text(-1.05, h/2, "h", ha="right", va="center", fontsize=12)
ax2.annotate("", xy=(0, -0.62), xytext=(b, -0.62), arrowprops=dict(arrowstyle="<->", lw=1.1))
ax2.text(b/2, -0.80, "b", ha="center", fontsize=12)

ax2.set_xlim(-1.55, b + s + 0.55)
ax2.set_ylim(-1.0, h + 0.55)
ax2.axis("off")
ax2.set_title("② 放大看这个截面：应力怎么分布", fontsize=12)

# 连接箭头
arrow = FancyArrowPatch((0.52, 0.50), (0.60, 0.50), transform=fig.transFigure,
                        arrowstyle="-|>", mutation_scale=22, color="#c0392b", lw=2)
fig.add_artist(arrow)

fig.suptitle("弯曲应力：上缘受压、下缘受拉、中间为零", fontsize=15, y=0.97)
fig.tight_layout(rect=[0, 0, 1, 0.93])
plt.savefig(r"D:\code\python\BeamSolver\弯曲应力总图.png", dpi=125, bbox_inches="tight")
print("ok")