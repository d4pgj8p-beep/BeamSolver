
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

L = 4.0
P = 10.0
PL = P * L

fig, axes = plt.subplots(2, 1, figsize=(9, 6))

# ===== 上图：悬臂梁示意 =====
ax = axes[0]
ax.set_xlim(-0.8, L + 0.9)
ax.set_ylim(-0.4, 2.2)
ax.axis("off")

# 墙
ax.add_patch(Rectangle((-0.55, 0.35), 0.3, 1.3, facecolor="#8899aa", edgecolor="black"))
for yy in np.linspace(0.4, 1.55, 8):
    ax.plot([-0.55, -0.25], [yy, yy - 0.12], color="black", lw=0.8)

# 梁
ax.plot([0, L], [1.0, 1.0], color="black", lw=8, solid_capstyle="butt")

# 端部载荷 P
ax.annotate("", xy=(L, 1.0), xytext=(L, 2.0),
            arrowprops=dict(arrowstyle="-|>", lw=2, color="#c0392b"))
ax.text(L + 0.12, 1.75, "P（向下的力）", color="#c0392b", fontsize=11)

# 支点标注
ax.text(-0.4, 1.75, "固定端 A\n(焊死在墙上)", ha="left", fontsize=10)
ax.text(L - 0.2, 0.55, "自由端 B", ha="right", fontsize=10)

# 长度标注
ax.annotate("", xy=(0, 0.2), xytext=(L, 0.2),
            arrowprops=dict(arrowstyle="<->", lw=1))
ax.text(L / 2, -0.12, "L = 4 m", ha="center", fontsize=10)

ax.set_title("悬臂梁：一端固定，一端悬空", fontsize=13)

# ===== 下图：弯矩图 =====
ax = axes[1]
x = np.linspace(0, L, 100)
M = P * (L - x)
ax.plot(x, M, color="#1f3864", lw=2.5)
ax.fill_between(x, 0, M, color="#1f3864", alpha=0.15)

ax.set_xlim(0, L)
ax.set_ylim(0, PL * 1.3)
ax.set_xlabel("x（从固定端量起，m）", fontsize=10)
ax.set_ylabel("M（kN·m）", fontsize=10)
ax.grid(True, alpha=0.3)

ax.annotate("固定端最大\nM_max = P·L = 40", xy=(0, PL), xytext=(0.6, PL * 1.08),
            fontsize=11, color="#c0392b",
            arrowprops=dict(arrowstyle="->", color="#c0392b"))
ax.annotate("自由端为 0", xy=(L, 0), xytext=(L - 1.5, PL * 0.25), fontsize=10)

ax.set_title("弯矩图：三角形，固定端最大", fontsize=13)

fig.tight_layout()
plt.savefig(r"D:\code\python\BeamSolver\悬臂梁示意.png", dpi=130)
print("ok")
