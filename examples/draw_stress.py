
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

fig, axes = plt.subplots(1, 2, figsize=(11, 5.5))

# ===== 左图：截面 + 应力分布 =====
ax = axes[0]
b, h = 1.0, 2.0
ax.add_patch(Rectangle((0, 0), b, h, facecolor="#eef2f8", edgecolor="#1f3864", lw=2))
ax.axhline(h/2, color="#c0392b", lw=1.2, ls="--")
ax.text(b/2, h/2 + 0.06, "中性轴（应力为 0）", ha="center", fontsize=9, color="#c0392b")

# 应力三角形：顶部受压（左），底部受拉（右）
ax.add_patch(Polygon([[0, h], [0, h/2], [-0.9, h]], closed=True, facecolor="#5b8bd0", alpha=0.45, edgecolor="#1f3864"))
ax.add_patch(Polygon([[0, 0], [0, h/2], [0.9, 0]], closed=True, facecolor="#c0392b", alpha=0.35, edgecolor="#c0392b"))
ax.text(-0.45, h - 0.12, "受压\n−σ_max", ha="center", fontsize=9, color="#1f3864")
ax.text(0.45, 0.18, "受拉\n+σ_max", ha="center", fontsize=9, color="#c0392b")
ax.annotate("", xy=(0, h), xytext=(0, 0), arrowprops=dict(arrowstyle="<->", lw=1))
ax.text(-0.05, h/2, "h", ha="right", va="center", fontsize=10)
ax.text(b/2, -0.18, "b", ha="center", fontsize=10)
ax.set_xlim(-1.2, 1.3); ax.set_ylim(-0.35, h + 0.35)
ax.axis("off")
ax.set_title("截面上的弯曲应力：三角形分布", fontsize=12)

# ===== 右图：弯曲的梁 =====
ax = axes[1]
x = np.linspace(0, 4, 200)
y = -0.6*np.sin(np.pi*x/4)
ax.plot(x, y, lw=8, color="#8fa3bf", solid_capstyle="round")
ax.plot(x, y + 0.12, lw=1.2, color="#c0392b", ls="--")
ax.plot(x, y - 0.12, lw=1.2, color="#1f3864", ls="--")
ax.text(0.1, 0.42, "上缘受压（缩短）", color="#1f3864", fontsize=9)
ax.text(0.1, -0.95, "下缘受拉（伸长）", color="#c0392b", fontsize=9)
ax.text(0.1, 0.12, "中性轴：长度不变", color="#c0392b", fontsize=9)
ax.set_xlim(-0.2, 4.3); ax.set_ylim(-1.25, 0.65)
ax.axis("off")
ax.set_title("梁弯曲时：一边压、一边拉", fontsize=12)

fig.suptitle("σ = M·y / I    离中性轴越远，应力越大", fontsize=14)
fig.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig(r"D:\code\python\BeamSolver\应力分布示意.png", dpi=120)
print("ok")
