
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

fig, axes = plt.subplots(1, 2, figsize=(12, 6))

# ================= 左：弯曲的梁 =================
ax = axes[0]
x = np.linspace(0, 4, 300)
A = 0.85
yc = -A * np.sin(np.pi * x / 4)
t = 0.34
yu = yc + t/2
yl = yc - t/2

ax.fill_between(x, yl, yu, color="#8fa3bf", alpha=0.85)

# 三条参考线
ax.plot(x, yu, color="#c0392b", lw=2)
ax.plot(x, yc, color="#1f3864", lw=1.6, ls="--")
ax.plot(x, yl, color="#2e7d32", lw=2)

# 右端标注
ax.annotate("上缘\n受压·缩短", xy=(3.9, yu[-1]), xytext=(4.15, yu[-1] + 0.45),
            fontsize=10, color="#c0392b",
            arrowprops=dict(arrowstyle="->", color="#c0392b"))
ax.annotate("中性轴\n长度不变", xy=(3.9, yc[-1]), xytext=(4.15, yc[-1] + 0.05),
            fontsize=10, color="#1f3864",
            arrowprops=dict(arrowstyle="->", color="#1f3864"))
ax.annotate("下缘\n受拉·伸长", xy=(3.9, yl[-1]), xytext=(4.15, yl[-1] - 0.5),
            fontsize=10, color="#2e7d32",
            arrowprops=dict(arrowstyle="->", color="#2e7d32"))

ax.set_xlim(-0.2, 5.6); ax.set_ylim(-1.5, 0.9)
ax.axis("off")
ax.set_title("① 梁弯下去时，三层各是什么状态", fontsize=12)

# ================= 右：截面 + 应力图 =================
ax = axes[1]
b, h = 1.0, 2.0
ax.add_patch(Rectangle((0, 0), b, h, facecolor="#eef2f8", edgecolor="#1f3864", lw=2))

# 中性轴
ax.axhline(h/2, color="#1f3864", lw=1.3, ls="--")

# 应力图（画在截面右侧，零线为截面右边缘 x=b）
s = 1.0
ax.add_patch(Polygon([[b, h], [b - s, h], [b, h/2]], closed=True,
                     facecolor="#c0392b", alpha=0.35, edgecolor="#c0392b"))
ax.add_patch(Polygon([[b, 0], [b + s, 0], [b, h/2]], closed=True,
                     facecolor="#2e7d32", alpha=0.35, edgecolor="#2e7d32"))

# 三条水平引线
for yy, c in [(h, "#c0392b"), (h/2, "#1f3864"), (0, "#2e7d32")]:
    ax.plot([0, b + 1.35], [yy, yy], color=c, lw=0.8, ls=":", alpha=0.8)

ax.text(-0.12, h, "上缘", ha="right", va="center", fontsize=11, color="#c0392b", fontweight="bold")
ax.text(-0.12, h/2, "中性轴", ha="right", va="center", fontsize=11, color="#1f3864", fontweight="bold")
ax.text(-0.12, 0, "下缘", ha="right", va="center", fontsize=11, color="#2e7d32", fontweight="bold")

ax.text(b - s/2, h + 0.12, "−σ_max（压）", ha="center", fontsize=10, color="#c0392b")
ax.text(b + s/2, -0.16, "+σ_max（拉）", ha="center", fontsize=10, color="#2e7d32")
ax.text(b + 0.05, h/2 + 0.12, "应力 = 0", ha="left", fontsize=9, color="#1f3864")

# 尺寸标注
ax.annotate("", xy=(-0.28, 0), xytext=(-0.28, h), arrowprops=dict(arrowstyle="<->", lw=1))
ax.text(-0.38, h/2, "h", ha="right", va="center", fontsize=11)
ax.annotate("", xy=(0, -0.35), xytext=(b, -0.35), arrowprops=dict(arrowstyle="<->", lw=1))
ax.text(b/2, -0.5, "b", ha="center", fontsize=11)

ax.set_xlim(-0.9, b + 1.45); ax.set_ylim(-0.75, h + 0.45)
ax.axis("off")
ax.set_title("② 截面上的应力：上缘最大、中性轴为零、下缘最大", fontsize=12)

fig.suptitle("σ = M·y / I    离中性轴越远，应力越大", fontsize=15, y=0.98)
fig.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig(r"D:\code\python\BeamSolver\应力分布示意2.png", dpi=120)
print("ok")
