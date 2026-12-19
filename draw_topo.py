# -*- coding: utf-8 -*-
"""综合布线卷绘图题参考图：图1拓扑图、图2信息点布置示意图"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Ellipse

# 中文字体
fp = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
try:
    fm.fontManager.addfont(fp)
    zh = fm.FontProperties(fname=fp)
except Exception:
    zh = fm.FontProperties(family="Noto Sans CJK SC")
plt.rcParams["axes.unicode_minus"] = False

OUT = "./"  # 改成你的输出目录

def box(ax, x, y, w, h, label, lx=None, ly=None, fs=11, bold=True, fc="#f2f7ff", ec="#2b5aa0"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4",
                                fc=fc, ec=ec, lw=1.6))
    ax.text(x + w/2, y + h/2, label, ha="center", va="center",
            fontproperties=zh, fontsize=fs, fontweight="bold" if bold else "normal")

def jack(ax, x, y, label, fs=9):
    """信息插座符号：小方块+编号"""
    ax.add_patch(Rectangle((x-1.2, y-1.2), 2.4, 2.4, fc="white", ec="#2b5aa0", lw=1.4))
    ax.plot([x-0.6, x+0.6], [y, y], color="#2b5aa0", lw=1.2)
    ax.text(x, y-3.6, label, ha="center", va="top", fontproperties=zh, fontsize=fs)

def sw_icon(ax, x, y, label):
    """交换机图标"""
    ax.add_patch(Rectangle((x-2.5, y-2.0), 5, 4, fc="white", ec="#333", lw=1.5))
    for i in range(3):
        ax.plot([x-2.5, x-3.6], [y-1.0+i, y-1.0+i], color="#333", lw=1.0)
    ax.text(x, y-4.2, label, ha="center", va="top", fontproperties=zh, fontsize=9)

def patch_panel_icon(ax, x, y, label):
    """配线架图标"""
    ax.add_patch(Rectangle((x-2.5, y-2.0), 5, 4, fc="white", ec="#333", lw=1.5))
    for i in range(4):
        ax.plot([x-1.8, x+1.8], [y-1.2+i*0.8, y-1.2+i*0.8], color="#333", lw=0.9)
    ax.text(x, y-4.2, label, ha="center", va="top", fontproperties=zh, fontsize=9)

# ============ 图1 拓扑图 ============
fig, ax = plt.subplots(figsize=(12, 9))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.set_title("图1　三层工作区网络拓扑图", fontproperties=zh, fontsize=17, fontweight="bold", pad=14)

# FD 框
ax.add_patch(Rectangle((30, 70), 40, 16, fc="#fdf3e3", ec="#c07000", lw=2))
ax.text(50, 83.6, "楼层配线间 FD", ha="center", va="center", fontproperties=zh, fontsize=12, fontweight="bold")
sw_icon(ax, 40, 74, "交换机")
patch_panel_icon(ax, 60, 74, "配线架")

# 南侧办公室框
ax.add_patch(Rectangle((6, 12), 46, 38, fc="#f2f7ff", ec="#2b5aa0", lw=2))
ax.text(29, 47.2, "南侧办公室（8个工位）", ha="center", va="center", fontproperties=zh, fontsize=12, fontweight="bold")
for i in range(4):
    jack(ax, 14 + i*10, 36, f"TO-0{i+1}")
    jack(ax, 14 + i*10, 22, f"TO-0{i+5}")

# 会议室框
ax.add_patch(Rectangle((60, 12), 34, 38, fc="#f2f7ff", ec="#2b5aa0", lw=2))
ax.text(77, 47.2, "会议室", ha="center", va="center", fontproperties=zh, fontsize=12, fontweight="bold")
jack(ax, 66, 30, "TO-09")
jack(ax, 74, 22, "TO-10")
jack(ax, 84, 30, "TP-01")

# 水平链路：插座 -> 母线 -> FD
ax.plot([14, 44], [59, 59], color="#c00000", lw=1.6)
ax.plot([50, 50], [59, 69], color="#c00000", lw=1.6)
for i in range(4):
    for (x, y) in [(14+i*10, 36), (14+i*10, 22)]:
        ax.plot([x, x], [y+1.5, 59], color="#c00000", lw=1.2)
        ax.plot([x, 50], [59, 59], color="#c00000", lw=1.2, alpha=0)
# 会议室点到母线
ax.plot([66, 84], [55, 55], color="#c00000", lw=1.6)
ax.plot([66, 66], [31.5, 55], color="#c00000", lw=1.2)
ax.plot([84, 84], [31.5, 55], color="#c00000", lw=1.2)
ax.plot([74, 74], [23.5, 55], color="#c00000", lw=1.2)
ax.plot([55, 55], [55, 55], color="#c00000")
ax.plot([55, 55], [55, 59], color="#c00000", lw=1.6)
ax.plot([55, 59], [55, 55], color="#c00000", lw=1.6)
ax.plot([59, 59], [55, 59], color="#c00000", lw=1.6)
ax.text(29, 61.5, "Cat 5e UTP", ha="center", va="bottom", fontproperties=zh, fontsize=9, color="#c00000")
ax.text(70, 57.5, "Cat 5e UTP", ha="center", va="bottom", fontproperties=zh, fontsize=9, color="#c00000")

# 图例
ax.add_patch(Rectangle((63, 57), 34, 25, fc="white", ec="#888", lw=1.2))
ax.text(80, 79.5, "图例", ha="center", va="center", fontproperties=zh, fontsize=11, fontweight="bold")
sw_icon(ax, 70, 74.5, "")
ax.text(76, 74.5, "交换机", ha="left", va="center", fontproperties=zh, fontsize=9)
patch_panel_icon(ax, 70, 68.5, "")
ax.text(76, 68.5, "配线架", ha="left", va="center", fontproperties=zh, fontsize=9)
ax.add_patch(Rectangle((68.8, 61.5), 2.4, 2.4, fc="white", ec="#2b5aa0", lw=1.4))
ax.text(76, 62.7, "TO 数据信息点", ha="left", va="center", fontproperties=zh, fontsize=9)
ax.add_patch(Rectangle((68.8, 58.0), 2.4, 2.4, fc="white", ec="#2b5aa0", lw=1.4))
ax.text(76, 59.2, "TP 语音信息点", ha="left", va="center", fontproperties=zh, fontsize=9)

fig.savefig(OUT + "图1_三层工作区网络拓扑图.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ============ 图2 信息点布置示意图 ============
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.5))
for a in (ax1, ax2):
    a.set_xlim(0, 100); a.set_ylim(0, 100); a.axis("off")
fig.suptitle("图2　工作区信息点布置示意图", fontproperties=zh, fontsize=16, fontweight="bold", y=0.98)

# 左：办公室
ax1.add_patch(Rectangle((4, 8), 92, 80, fc="#f2f7ff", ec="#2b5aa0", lw=2))
ax1.text(50, 84, "南侧办公室（8个工位）", ha="center", va="center", fontproperties=zh, fontsize=12, fontweight="bold")
for i in range(8):
    x = 10 + i*10.5
    ax1.add_patch(Rectangle((x, 55), 8, 18, fc="#e8eef8", ec="#2b5aa0", lw=1.2))
    ax1.text(x+4, 67, f"工位{i+1}", ha="center", va="center", fontproperties=zh, fontsize=8.5)
    # 墙面上插座（工位下方墙面）
    ax1.add_patch(Rectangle((x+2.8, 48), 2.4, 2.4, fc="white", ec="#c00000", lw=1.4))
    ax1.plot([x+3.2, x+4.8], [49.2, 49.2], color="#c00000", lw=1.2)
    ax1.text(x+4, 43.5, f"TO-0{i+1}", ha="center", va="top", fontproperties=zh, fontsize=8)
ax1.annotate("信息插座：墙面安装，底边距地300mm\n与电源插座水平间距≥100mm",
             xy=(50, 20), ha="center", va="center", fontproperties=zh, fontsize=10,
             bbox=dict(fc="#fff7e6", ec="#c07000", lw=1.2))
ax1.text(50, 2, "（每个工位1个数据信息点，共8个）", ha="center", va="center", fontproperties=zh, fontsize=9.5, color="#666")

# 右：会议室
ax2.add_patch(Rectangle((4, 8), 92, 80, fc="#f2f7ff", ec="#2b5aa0", lw=2))
ax2.text(50, 84, "会议室", ha="center", va="center", fontproperties=zh, fontsize=12, fontweight="bold")
ax2.add_patch(Ellipse((50, 58), 46, 18, fc="#e8eef8", ec="#2b5aa0", lw=1.5))
ax2.text(50, 58, "会议桌", ha="center", va="center", fontproperties=zh, fontsize=11)
# 桌面信息点
for (x, lab) in [(36, "TO-09"), (64, "TO-10")]:
    ax2.add_patch(Rectangle((x-1.2, 58-1.2), 2.4, 2.4, fc="white", ec="#c00000", lw=1.4))
    ax2.plot([x-0.6, x+0.6], [58, 58], color="#c00000", lw=1.2)
    ax2.text(x, 54.5, lab, ha="center", va="top", fontproperties=zh, fontsize=8.5)
ax2.annotate("TO-09、TO-10：会议桌面信息点（桌面安装）\n供会议终端与临时笔记本接入",
             xy=(50, 44), ha="center", va="center", fontproperties=zh, fontsize=9.5,
             bbox=dict(fc="#fff7e6", ec="#c07000", lw=1.2))
# 墙面语音点
ax2.add_patch(Rectangle((86, 24), 2.4, 2.4, fc="white", ec="#c00000", lw=1.4))
ax2.plot([86.4, 88.0], [25.2, 25.2], color="#c00000", lw=1.2)
ax2.text(87.2, 20, "TP-01", ha="center", va="top", fontproperties=zh, fontsize=8.5)
ax2.annotate("TP-01：语音信息点，墙面安装\n底边距地300mm（接电话机）",
             xy=(87, 34), ha="center", va="bottom", fontproperties=zh, fontsize=9,
             bbox=dict(fc="#f2f7ff", ec="#2b5aa0", lw=1.0))
ax2.text(50, 2, "（2个数据点＋1个语音点）", ha="center", va="center", fontproperties=zh, fontsize=9.5, color="#666")

fig.savefig(OUT + "图2_工作区信息点布置示意图.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("done")
