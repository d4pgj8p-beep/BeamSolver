"""
梁求解器 Beam Solver
====================
支持三种工况：简支梁均布载荷 / 简支梁跨中集中力 / 悬臂梁端部集中力
输出：剪力图、弯矩图、挠度曲线，以及弯曲应力校核

单位约定：全部使用国际单位制（N, m, Pa）
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------- 默认参数 ----------
E_DEFAULT = 200e9      # 弹性模量 Pa（钢）
B_DEFAULT = 0.1        # 截面宽 m
H_DEFAULT = 0.1        # 截面高 m
SIGMA_ALLOW = 160e6    # 许用应力 Pa（Q235）


def solve_beam(L, q, P, kind, E=E_DEFAULT, b=B_DEFAULT, h=H_DEFAULT):
    """求解梁的剪力、弯矩、挠度。

    参数
    ----
    L    : 跨度 (m)
    q    : 均布载荷 (N/m)，仅 uniform 工况使用
    P    : 集中力 (N)，point_mid / cantilever 工况使用
    kind : "uniform" | "point_mid" | "cantilever"
    E,b,h: 材料与截面参数

    返回
    ----
    x, V, M, w : 位置、剪力、弯矩、挠度（全部为 ndarray）
    """
    I = b * h ** 3 / 12
    EI = E * I
    x = np.linspace(0, L, 201)

    if kind == "uniform":
        V = q * L / 2 - q * x
        M = q * x * (L - x) / 2
        w = q * x * (L**3 - 2 * L * x**2 + x**3) / (24 * EI)

    elif kind == "point_mid":
        V = np.where(x < L / 2, P / 2, -P / 2)
        M = np.where(x <= L / 2, P * x / 2, P * (L - x) / 2)
        wl = P * x * (3 * L**2 - 4 * x**2) / (48 * EI)
        wr = P * (L - x) * (3 * L**2 - 4 * (L - x) ** 2) / (48 * EI)
        w = np.where(x <= L / 2, wl, wr)

    elif kind == "cantilever":
        V = np.full_like(x, P)
        M = P * (L - x)
        w = P * x**2 * (3 * L - x) / (6 * EI)

    else:
        raise ValueError("kind 只能是 uniform / point_mid / cantilever")

    return x, V, M, w


def check_stress(M, b=B_DEFAULT, h=H_DEFAULT, sigma_allow=SIGMA_ALLOW):
    """弯曲应力校核。返回 (最大应力 Pa, 安全系数)。"""
    Wz = b * h ** 2 / 6          # 抗弯截面系数 m^3
    sigma_max = np.max(M) / Wz   # Pa
    return sigma_max, sigma_allow / sigma_max


def plot_all(x, V, M, w, kind, outfile=None):
    """画三张子图：剪力、弯矩、挠度。"""
    fig, axes = plt.subplots(3, 1, figsize=(8, 9))

    axes[0].plot(x, V)
    axes[0].set_ylabel("V (N)")
    axes[0].set_title("Shear force")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(x, M)
    axes[1].set_ylabel("M (N·m)")
    axes[1].set_title("Bending moment")
    axes[1].grid(True, alpha=0.3)

    axes[2].plot(x, -w * 1000, color="#c0392b")
    axes[2].set_ylabel("w (mm)")
    axes[2].set_xlabel("x (m)")
    axes[2].set_title("Deflection (downward)")
    axes[2].grid(True, alpha=0.3)

    fig.tight_layout()
    if outfile:
        fig.savefig(outfile, dpi=120)
        print(f"[saved] {outfile}")
    return fig


if __name__ == "__main__":
    L, q, P = 4.0, 5000.0, 10000.0
    kind = "uniform"

    x, V, M, w = solve_beam(L, q, P, kind)
    sigma, n = check_stress(M, B_DEFAULT, H_DEFAULT)

    print("=" * 46)
    print(f"工况: {kind}   L = {L} m")
    print(f"最大弯矩: {M.max():.1f} N·m   (x = {x[M.argmax()]:.2f} m)")
    print(f"最大挠度: {w.max() * 1000:.2f} mm")
    print(f"最大应力: {sigma / 1e6:.1f} MPa")
    print(f"安全系数: {n:.2f}  ->  {'安全' if n > 1 else '不安全'}")
    print("=" * 46)

    plot_all(x, V, M, w, kind, outfile=f"figures/output_{kind}.png")
