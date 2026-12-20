# -*- coding: utf-8 -*-
"""生成《吉林省G331沿线近三年体育赛事盘点与城市对比报告》图表"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "WenQuanYi Micro Hei"
plt.rcParams["axes.unicode_minus"] = False

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "charts")
os.makedirs(OUT, exist_ok=True)

NAVY = "#0b2a5b"
BLUE = "#2563eb"
TEAL = "#0f766e"
AMBER = "#d97706"
RED = "#dc2626"
GRAY = "#64748b"
LIGHT = "#93c5fd"


def _style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=9)


def chart_series_scale():
    """图1：边境系列赛各站参赛规模"""
    labels = [
        "和龙站\n2024",
        "珲春站\n2024",
        "通化站\n2025",
        "长白山站\n2024",
        "集安站\n2025",
        "临江站\n2025",
        "珲春站\n2025",
        "长白站\n2024",
        "集安站\n2024",
        "临江站\n2024",
        "江源站\n2025",
    ]
    values = [9478, 5000, 4000, 3000, 2500, 2100, 2000, 2000, 2000, 2000, 2000]
    colors = [NAVY if "2024" in lb else BLUE for lb in labels]

    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    x = range(len(labels))
    ax.bar(list(x), values, color=colors, width=0.68)
    for i, v in enumerate(values):
        ax.text(i, v + 120, f"{v}", ha="center", fontsize=8.5, color="#0f172a")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.2)
    ax.set_ylabel("参赛人数（人）")
    ax.set_ylim(0, 11500)
    ax.set_title("图1  边境森林马拉松系列赛主要站点参赛规模（2024—2025）", fontsize=12, pad=10)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=NAVY, label="2024年首届"), Patch(color=BLUE, label="2025年第二届")],
              frameon=False, fontsize=9)
    _style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart1_series_scale.png"), dpi=200)
    plt.close(fig)


def chart_season():
    """图2：G331沿线重点赛事的月份分布"""
    months = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
    # 按本报告盘点的重点赛事计次，同一赛事跨月只计入开赛月
    counts = [4, 0, 2, 1, 2, 6, 4, 1, 14, 2, 0, 3]
    colors = []
    for i in range(12):
        if counts[i] == 0:
            colors.append("#e2e8f0")
        elif i in (0, 1, 11):
            colors.append("#38bdf8")
        elif i in (5, 6, 7, 8):
            colors.append(BLUE)
        else:
            colors.append(LIGHT)

    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    ax.bar(months, counts, color=colors, width=0.66)
    for i, v in enumerate(counts):
        ax.text(i, v + 0.15, str(v), ha="center", fontsize=9)
    ax.set_ylabel("重点赛事场次")
    ax.set_ylim(0, 17)
    ax.set_title("图2  G331沿线重点体育赛事的月份分布（2023—2026盘点样本）", fontsize=12, pad=10)
    ax.text(0.0, -0.22, "注：9月最密，6—9月合计占样本约三分之二；12—1月为冰雪赛事窗口。样本为公开报道可核实的重点赛事，不含基层群众活动。",
            transform=ax.transAxes, fontsize=8, color=GRAY)
    _style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart2_season.png"), dpi=200)
    plt.close(fig)


def chart_compare_marathon():
    """图3：对比城市与沿线代表赛事规模"""
    labels = ["长春马拉松", "吉林市马拉松", "沈阳马拉松", "锦州马拉松", "和龙半程马拉松", "珲春边境马拉松", "集安边境马拉松"]
    y2023 = [3.0, 3.0, 2.5, 0.38, 0.84, None, None]
    y2024 = [3.0, 3.0, 1.6, 1.0, 0.95, 0.50, 0.20]
    y2025 = [3.5, 3.0, 2.0, 1.0, 1.0, 0.20, 0.25]

    fig, ax = plt.subplots(figsize=(9.2, 4.8))
    import numpy as np
    x = np.arange(len(labels))
    w = 0.25
    def vals(arr):
        return [0 if v is None else v for v in arr]
    ax.bar(x - w, vals(y2023), width=w, label="2023", color=LIGHT)
    ax.bar(x, vals(y2024), width=w, label="2024", color=BLUE)
    ax.bar(x + w, vals(y2025), width=w, label="2025", color=NAVY)
    for i, (a, b, c) in enumerate(zip(y2023, y2024, y2025)):
        for dx, v in ((-w, a), (0, b), (w, c)):
            if v:
                ax.text(i + dx, v + 0.06, f"{v:g}", ha="center", fontsize=7.4)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.4)
    ax.set_ylabel("参赛规模（万人）")
    ax.set_ylim(0, 4.2)
    ax.set_title("图3  对比城市马拉松与G331沿线代表路跑的参赛规模", fontsize=12, pad=10)
    ax.legend(frameon=False, fontsize=9, ncol=3, loc="upper right")
    ax.text(0.0, -0.20, "注：沈阳2023年含健康跑、欢乐跑；2024年起只计全程与半程。和龙2023年为实际8441人，2025年按公布规模1万人。珲春2025年报道为2000余人。",
            transform=ax.transAxes, fontsize=7.8, color=GRAY)
    _style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart3_compare.png"), dpi=200)
    plt.close(fig)


def chart_source():
    """图4：已公布的外地/省外参赛或观众占比"""
    labels = [
        "吉林市马拉松\n2024省外",
        "通化边境欢乐跑\n2026域外",
        "东北100跑山赛\n2023省外约",
        "锦州家庭帆船赛\n2025外地",
        "沈阳三大球观众\n2025外地",
        "吉林市马拉松\n2023省外",
        "长春瓦萨滑雪节\n2026外籍",
        "长春马拉松\n2023省外",
    ]
    values = [55.7, 65.0, 49.5, 50.0, 35.0, 32.5, 13.7, 13.0]
    colors = [TEAL, TEAL, BLUE, AMBER, AMBER, BLUE, GRAY, GRAY]

    fig, ax = plt.subplots(figsize=(9.0, 4.6))
    y = list(range(len(labels)))[::-1]
    ax.barh(y, values, color=colors, height=0.62)
    for yi, v in zip(y, values):
        ax.text(v + 0.8, yi, f"{v:g}%", va="center", fontsize=9)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.6)
    ax.set_xlim(0, 82)
    ax.set_xlabel("占比（%）")
    ax.set_title("图4  已公开的外地参赛或观众占比（口径不完全一致，仅作对照）", fontsize=12, pad=10)
    ax.axvline(50, color=RED, lw=0.8, ls="--")
    _style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart4_source.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    chart_series_scale()
    chart_season()
    chart_compare_marathon()
    chart_source()
    print("ok", os.listdir(OUT))
