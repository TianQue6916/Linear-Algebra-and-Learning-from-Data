# -*- coding: utf-8 -*-
"""
p58_norm_static.png —— 单位球的三种尺子，与 p 的临界值

左：L1/L2/Linf 三条单位球 + 线性目标的最先接触点（顶点，一个坐标为 0）
右：p 参数族（4, 2, 1, 0.5），p<1 向内凹陷，对角交点 x=2^(-1/p)

用法：python make_static.py [输出目录]   默认写到源码同目录
（本机 python 进程对 D: 盘无写权限、bash 有，故支持指定可写目录后拷回）
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

DEFAULT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DIR
os.makedirs(OUT_DIR, exist_ok=True)
OUT = os.path.join(OUT_DIR, 'p58_norm_static.png')


# ---------- 数学 ----------
def ball_xy(p, n=4000):
    """|x|^p+|y|^p=1 的极坐标参数化：r=(|cos|^p+|sin|^p)^(-1/p)"""
    th = np.linspace(0.0, 2.0 * np.pi, n)
    c, s = np.abs(np.cos(th)), np.abs(np.sin(th))
    r = (c ** p + s ** p) ** (-1.0 / p)
    return r * np.cos(th), r * np.sin(th)


def l1_intersections(a, b, c):
    """求 a x + b y = c 与 |x|+|y|=1 的全部交点（四个象限解析求解）"""
    pts = []
    for s1 in (+1, -1):
        for s2 in (+1, -1):
            M = np.array([[s1, s2], [a, b]], dtype=float)   # s1*x + s2*y = 1
            if abs(np.linalg.det(M)) < 1e-12:
                continue
            x, y = np.linalg.solve(M, np.array([1.0, c]))
            if s1 * x >= -1e-9 and s2 * y >= -1e-9:          # 落在该象限那条边上
                pts.append((round(float(x), 10), round(float(y), 10)))
    return sorted(set(pts))


def diag_cross(p):
    """y=x 与 |x|^p+|y|^p=1 在第一象限的交点坐标：x = 2^(-1/p)"""
    return 2.0 ** (-1.0 / p)


print('=== 直线 x+2y=c 与 L1 球 |x|+|y|=1 的交点（解析解）===')
for c in (1.25, 1.0, 2.0):
    print(f'  c={c:<6} -> {l1_intersections(1.0, 2.0, c)}')
print('=== R(p)=||v+w||_p-||v||_p-||w||_p = 2^(1/p)-2 ===')
for p in (4.0, 2.0, 1.0, 0.5, 0.4):
    print(f'  p={p:<4} R={2.0 ** (1.0 / p) - 2.0:+.4f}   y=x 交点 x=2^(-1/p)={diag_cross(p):.4f}')
print(f'=== p=0.5 对角交点 (0.25,0.25) 到原点 = {np.hypot(0.25, 0.25):.6f} ===')


# ---------- 画布 ----------
W_IN, H_IN, DPI = 20.0, 8.0, 150
fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI)
fig.patch.set_facecolor('white')

# 手动定位：w*20 == h*8 ⇒ 数据框在物理尺寸上就是正方形，set_aspect('equal') 不再收缩它
BW, BH = 0.295, 0.295 * W_IN / H_IN          # 0.7375
axL = fig.add_axes([0.030, 0.085, BW, BH])
axR = fig.add_axes([0.455, 0.085, BW, BH])
CENTER = 0.390

fig.text(CENTER, 0.945, '单位球的三种尺子，与 $p$ 的临界值',
         fontsize=30, ha='center', va='center', weight='bold', color='#111111')
fig.add_artist(Line2D([CENTER, CENTER], [0.060, 0.890], transform=fig.transFigure,
                      color='#cfcfcf', lw=2.0, zorder=0))

BOX = dict(boxstyle='round,pad=0.22', fc='white', ec='none', alpha=0.88)


def setup(ax):
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect('equal')
    ax.set_xlabel('$x$', fontsize=15)
    ax.set_ylabel('$y$', fontsize=15)
    ax.tick_params(labelsize=12)
    ax.axhline(0, color='#cccccc', lw=0.8, zorder=0)
    ax.axvline(0, color='#cccccc', lw=0.8, zorder=0)


# ================= 左面板：三种球 + 最优解先碰角 =================
setup(axL)

axL.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color='crimson', lw=2.6, zorder=3)      # L1 菱形
th = np.linspace(0, 2 * np.pi, 720)
axL.plot(np.cos(th), np.sin(th), color='#1f6fd0', lw=2.2, zorder=3)                   # L2 圆
axL.plot([1, 1, -1, -1, 1], [1, -1, -1, 1, 1], color='#2e9e4f', lw=2.2,
         ls=(0, (6, 3)), zorder=3)                                                    # Linf 正方形

# 曲线贴身标注（不做远处图例）
axL.text(0.30, 0.52, r'$\ell_1$', color='crimson', fontsize=18, ha='center', va='center', zorder=6)
axL.text(-0.72, 0.63, r'$\ell_2$', color='#1f6fd0', fontsize=18, ha='center', va='center', zorder=6)
axL.text(0.74, 1.10, r'$\ell_\infty$', color='#2e9e4f', fontsize=18, ha='center', va='center', zorder=6)

# 四个顶点 + 贴身坐标文本
for x, y, dx, dy, ha, va in [(1, 0, 0.11, -0.02, 'left', 'top'),
                             (-1, 0, -0.11, -0.02, 'right', 'top'),
                             (0, 1, -0.12, 0.08, 'right', 'bottom'),
                             (0, -1, -0.10, -0.11, 'right', 'top')]:
    axL.plot([x], [y], 'o', ms=9, color='black', zorder=7)
    axL.text(x + dx, y + dy, f'({x},{y})', fontsize=15, ha=ha, va=va,
             color='black', zorder=8, bbox=BOX)

# 支撑线 x+2y=2：与 L1 球只有唯一公共点 (0,1)（唯一支撑点）
xs = np.array([-1.02, 1.02])
axL.plot(xs, (2.0 - xs) / 2.0, color='black', lw=2.0, zorder=4)
axL.text(-1.30, 1.42, r'$x+2y=2$', fontsize=16, rotation=-26.57, rotation_mode='anchor',
         ha='left', va='center', color='black', zorder=8)

# first contact：箭头指向顶点 (0,1)，该点 x=0
axL.annotate('first contact（最先接触点）\n$x=0$，即该坐标被压成 0',
             xy=(0.055, 1.03), xytext=(0.24, 1.30),
             fontsize=14, ha='left', va='bottom', color='crimson',
             arrowprops=dict(arrowstyle='-|>', color='crimson', lw=2.0, shrinkA=2, shrinkB=3,
                             connectionstyle='arc3,rad=0.20'),
             zorder=9)

axL.set_title(r'$\ell_1$ 球的顶点落在坐标轴上：' + '\n' + r'最小化先碰角，于是有坐标被压成 0',
              fontsize=18, pad=14, color='#111111')

# ================= 右面板：p 参数族 =================
setup(axR)

for p, c, lw, ls in [(4, '#7b5aa6', 2.2, '-'),
                     (2, '#1f6fd0', 2.2, '-'),
                     (1, 'crimson', 2.0, (0, (5, 2.5))),
                     (0.5, '#cc0000', 3.6, '-')]:
    X, Y = ball_xy(p)
    axR.plot(X, Y, color=c, lw=lw, ls=ls, zorder=4)

# p<1 的凹陷：p=0.5 球相对 p=1 球缺掉的那块（第一象限，曲线与弦 x+y=1 之间）
xq = np.linspace(0.0, 1.0, 1200)
yq = (1.0 - xq ** 0.5) ** 2
axR.fill_between(xq, yq, 1.0 - xq, where=(yq <= 1.0 - xq), facecolor='red', alpha=0.12,
                 hatch='///', edgecolor='red', lw=0.0, zorder=2)

# 曲线贴身标注（各贴各的曲线，白底避免压线）
axR.text(0.58, 1.05, r'$p=4$', color='#7b5aa6', fontsize=16, ha='left', va='center', zorder=9, bbox=BOX)
axR.text(0.58, 0.87, r'$p=2$', color='#1f6fd0', fontsize=16, ha='left', va='center', zorder=9, bbox=BOX)
axR.text(0.26, 0.66, r'$p=1$', color='crimson', fontsize=16, ha='left', va='center', zorder=9, bbox=BOX)
axR.text(0.72, 0.06, r'$p=0.5$', color='#cc0000', fontsize=18, ha='left', va='center',
         weight='bold', zorder=9, bbox=BOX)

# 对角交点 (0.25,0.25)：到原点 0.3536 < 1
xd = diag_cross(0.5)
axR.plot([0.0, xd], [0.0, xd], color='#555555', ls=(0, (5, 3)), lw=1.6, zorder=6)
axR.plot([xd], [xd], 'o', ms=9, color='black', zorder=8)
axR.text(xd - 0.045, xd - 0.03, '(0.25, 0.25)', fontsize=15, ha='right', va='top',
         color='black', zorder=9, bbox=BOX)
axR.text(0.33, 0.40, '到原点 0.3536 < 1\n（圆上那一点是 1）', fontsize=15, ha='left', va='center',
         color='#b00020', zorder=9, bbox=BOX)
# 对照：圆 r=1 上的对角点 0.7071，用虚线箭头量出差距
axR.plot([0.70711], [0.70711], 'o', ms=7, color='#1f6fd0', mfc='white', zorder=7)
axR.annotate('', xy=(0.7071, 0.7071), xytext=(xd + 0.03, xd + 0.03),
             arrowprops=dict(arrowstyle='-|>', color='#b00020', lw=1.5, ls='--',
                             shrinkA=2, shrinkB=2), zorder=7)

axR.set_title(r'$p<1$ 球向内凹陷：' + '\n' + r'三角不等式在这一侧失效',
              fontsize=18, pad=14, color='#111111')

fig.savefig(OUT, bbox_inches='tight', facecolor='white', pad_inches=0.12)
im = Image.open(OUT)
print('saved', OUT, im.size, os.path.getsize(OUT), 'bytes')
