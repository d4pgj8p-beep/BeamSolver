
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

fig, axes = plt.subplots(3, 1, figsize=(10, 10))

# ---------- 图1：曲率是什么 ----------
ax = axes[0]
x = np.linspace(0, 1, 200)
y1 = 0.12 * np.sin(np.pi * x)
y2 = 0.42 * np.sin(np.pi * x)
ax.plot(x, y1, lw=2.5, label="弯得缓：曲率小，R 大")
ax.plot(x, y2, lw=2.5, label="弯得急：曲率大，R 小")
ax.axhline(0, color="gray", lw=0.8, ls="--")

# 标注曲率圆
th = np.linspace(0, 2*np.pi, 200)
ax.plot(0.5 + 0.30*np.cos(th), 0.42 - 0.42 + 0.30*np.sin(th) + 0.30, color="#c0392b", lw=1, ls=":")
ax.annotate("R = 1/曲率\n（弯得越急，R 越小）", xy=(0.5, 0.30), xytext=(0.62, 0.30),
            fontsize=10, color="#c0392b")

ax.set_title("① 曲率 w''：衡量「弯得有多急」", fontsize=13)
ax.set_xlim(0, 1); ax.set_ylim(-0.5, 0.55)
ax.axis("off"); ax.legend(loc="lower left", fontsize=9)

# ---------- 图2：EI 的影响 ----------
ax = axes[1]
L = 4.0
q = 5000.0
E0 = 200e9
b = 0.1
h = 0.1
I0 = b*h**3/12
EI0 = E0*I0

xs = np.linspace(0, L, 200)
def w_uniform(xx, EI):
    return q*xx*(L**3 - 2*L*xx**2 + xx**3)/(24*EI)

for fac, c, lab in [(1, "#c0392b", "EI"), (2, "#e67e22", "2EI"), (8, "#2e7d32", "8EI")]:
    ax.plot(xs, -w_uniform(xs, EI0*fac)*1000, lw=2.2, color=c, label=f"{lab}（挠度 = 原来的 1/{fac}）")

ax.set_title("② EI 越大，弯得越少（M 不变）", fontsize=13)
ax.set_xlabel("x (m)"); ax.set_ylabel("挠度 (mm，向下为正)")
ax.grid(True, alpha=0.3); ax.legend(fontsize=9)

# ---------- 图3：截面高度的影响 ----------
ax = axes[2]
for hh, c, lab in [(0.05, "#c0392b", "h = 50 mm"), (0.10, "#2e7d32", "h = 100 mm"), (0.20, "#1f3864", "h = 200 mm")]:
    II = b*hh**3/12
    ax.plot(xs, -w_uniform(xs, E0*II)*1000, lw=2.2, color=c, label=lab)

ax.set_title("③ 截面高度翻倍，挠度变成 1/8（因为 I 里有 h³）", fontsize=13)
ax.set_xlabel("x (m)"); ax.set_ylabel("挠度 (mm)")
ax.grid(True, alpha=0.3); ax.legend(fontsize=9)

fig.suptitle("EI·w'' = M   三个要素各管什么", fontsize=15, y=0.995)
fig.tight_layout(rect=[0, 0, 1, 0.98])
plt.savefig(r"D:\code\python\BeamSolver\弯曲方程示意.png", dpi=120)
print("ok")
