# -*- coding: utf-8 -*-
"""
p58_norm.gif —— 联动动图：p 从 4.0 连续降到 0.4，左右两个面板由同一个 render(t) 驱动

左面板：|x|^p+|y|^p=1 的球随 p 连续变形（灰色虚线菱形 = p=1 参照），p<1 时凹陷处半透明红色填充，
        并画一条贯穿的竖直参考线 x=2^(-1/p)（该线与 y=x 的交点就是球沿对角线的伸出量）。
右面板：三角不等式残差 R(p)=||v+w||_p-||v||_p-||w||_p = 2^(1/p)-2，移动圆点标当前 p。
两个面板共享同一个 p：同色（深红）虚线竖标 + 同一个 `p = ...` 数值。

用法：python make_anim.py [输出目录]
  → <输出目录>/frames/f000.png ... f071.png
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

DEFAULT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DIR
FRAMES = os.path.join(OUT_DIR, 'frames')
os.makedirs(FRAMES, exist_ok=True)

P_START, P_END = 4.0, 0.4
NFRAME = 72

CURVE_COOL = '#1f6fd0'      # p >= 1
CURVE_HOT = '#cc0000'       # p < 1
MARK = '#cc0000'            # 两个面板共用的"当前 p"标记色
BOX = dict(boxstyle='round,pad=0.30', fc='white', ec='#dddddd', alpha=0.92)


def ball_xy(p, n=3000):
    th = np.linspace(0.0, 2.0 * np.pi, n)
    c, s = np.abs(np.cos(th)), np.abs(np.sin(th))
    r = (c ** p + s ** p) ** (-1.0 / p)
    return r * np.cos(th), r * np.sin(th)


def R(p):
    """R(p) = ||v+w||_p - ||v||_p - ||w||_p,  v=(1,0), w=(0,1)  ⇒  2^(1/p) - 2"""
    return 2.0 ** (1.0 / p) - 2.0


fig = plt.figure(figsize=(13, 6), dpi=100)
fig.patch.set_facecolor('white')
axL = fig.add_axes([0.040, 0.125, 0.350, 0.7575])   # 0.35*13 = 0.7575*6 = 4.55 in → 正方形
axR = fig.add_axes([0.455, 0.125, 0.515, 0.7575])

pv = np.linspace(P_END, P_START, 800)
Rv = R(pv)


def render(t, path):
    p = P_START + (P_END - P_START) * t
    hot = p < 1.0

    # ---------------- 左：ℓp 球 ----------------
    axL.cla()
    axL.set_xlim(-1.55, 1.55)
    axL.set_ylim(-1.55, 1.55)
    axL.set_aspect('equal')
    axL.set_xlabel('$x$', fontsize=13)
    axL.set_ylabel('$y$', fontsize=13)
    axL.tick_params(labelsize=10)
    axL.axhline(0, color='#dddddd', lw=0.8, zorder=0)
    axL.axvline(0, color='#dddddd', lw=0.8, zorder=0)

    # p=1 参照：灰色虚线菱形 + y=x 对角线
    axL.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color='#9a9a9a', lw=1.8,
             ls=(0, (5, 3)), zorder=2)
    axL.plot([-1.45, 1.45], [-1.45, 1.45], color='#c4c4c4', lw=1.0,
             ls=(0, (1, 3)), zorder=1)
    axL.text(0.72, -0.34, r'$p=1$', color='#7a7a7a', fontsize=12, ha='center', va='center',
             zorder=6, bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.75))

    X, Y = ball_xy(p)
    col = CURVE_HOT if hot else CURVE_COOL
    axL.plot(X, Y, color=col, lw=3.0, zorder=4)

    # p<1：凹陷（第一象限里 p=1 菱形与曲线之间缺掉的那块）
    if hot:
        xq = np.linspace(0.0, 1.0, 600)
        yq = (1.0 - xq ** p) ** (1.0 / p)
        axL.fill_between(xq, yq, 1.0 - xq, where=(yq <= 1.0 - xq),
                         facecolor='red', alpha=0.16, lw=0, zorder=1)

    # 贯穿竖线：球与 y=x 的交点横坐标 x = 2^(-1/p)
    xd = 2.0 ** (-1.0 / p)
    axL.axvline(xd, color=MARK, lw=1.6, ls=(0, (4, 3)), alpha=0.85, zorder=5)
    axL.plot([xd], [xd], 'o', ms=8, color=MARK, zorder=8)
    axL.text(xd - 0.07, 1.24, f'x = {xd:.3f}', color=MARK, fontsize=12,
             ha='right', va='center', zorder=9, bbox=BOX)

    axL.text(0.035, 0.955, f'p = {p:.2f}', transform=axL.transAxes, fontsize=17,
             weight='bold', color=MARK if hot else '#1b1b1b', ha='left', va='top',
             bbox=BOX, zorder=10)
    axL.set_title(r'$\ell_p$ 单位球' + ('：凹陷，三角不等式失效' if hot else '：$p\\geq 1$ 时是凸的'),
                  fontsize=15, pad=9, color=(CURVE_HOT if hot else '#1b1b1b'))

    # ---------------- 右：R(p) ----------------
    axR.cla()
    axR.set_xlim(0.30, 4.10)
    axR.set_ylim(-1.6, 4.2)
    axR.set_xlabel('$p$', fontsize=13)
    axR.set_ylabel(r'$R(p)$', fontsize=13)
    axR.tick_params(labelsize=10)
    axR.grid(alpha=0.18, lw=0.7)

    axR.axvspan(P_END, 1.0, color='#ffd6d6', alpha=0.55, lw=0, zorder=0)
    axR.text(0.70, -1.32, '三角不等式失效区', fontsize=11, color='#b00020',
             ha='center', va='center', zorder=2)

    axR.axhline(0.0, color='#7a7a7a', lw=1.2, zorder=1)
    axR.axvline(1.0, color='#7a7a7a', lw=1.2, ls=(0, (4, 3)), zorder=1)
    axR.plot(pv, Rv, color='#333333', lw=2.2, zorder=3)
    axR.plot([1.0], [0.0], 'o', ms=7, color='#333333', mfc='white', zorder=5)
    axR.text(1.06, 0.16, r'$R(1)=0$', fontsize=12, color='#333333', ha='left', va='bottom', zorder=6)

    # 当前 p（与左面板同色、同一条 p 语义）
    axR.axvline(p, color=MARK, lw=1.6, ls=(0, (4, 3)), alpha=0.85, zorder=4)
    axR.plot([p], [R(p)], 'o', ms=9, color=MARK, zorder=8)
    axR.text(0.975, 0.955, f'R = {R(p):.4f}', transform=axR.transAxes, fontsize=16,
             weight='bold', color=MARK if hot else '#1b1b1b', ha='right', va='top',
             bbox=BOX, zorder=10)
    axR.set_title(r'三角不等式残差 $R(p)=2^{1/p}-2$', fontsize=15, pad=9, color='#1b1b1b')

    fig.suptitle('同一个 $p$：球的形状 与 三角不等式残差', fontsize=17, y=0.985)
    fig.savefig(path, facecolor='white')
    return p, R(p), hot


if __name__ == '__main__':
    for i in range(NFRAME):
        t = i / (NFRAME - 1)
        p, rv, hot = render(t, os.path.join(FRAMES, f'f{i:03d}.png'))
        if i in (0, NFRAME // 2, NFRAME - 1):
            print(f'frame {i:03d}: p={p:.3f} R={rv:+.4f} hot={hot}')
    print('frames ->', FRAMES, NFRAME, '张')
