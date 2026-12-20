# -*- coding: utf-8 -*-
"""生成《通化周边自然保护地生态容量与客流收入分析报告》图表"""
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


def _style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=9)


def chart_capacity():
    labels = ["龙湾群\n（省清单）", "长白山北\n（2015核定）", "长白山西\n（2015核定）", "五女峰\n（省清单）", "杨靖宇陵园\n（省清单）", "高句丽景区\n（省清单）"]
    values = [8.3, 2.68, 1.39, 0.35, 0.48, 0.19]
    colors = [TEAL, NAVY, NAVY, BLUE, BLUE, BLUE]
    fig, ax = plt.subplots(figsize=(8.8, 4.4))
    ax.bar(labels, values, color=colors, width=0.62)
    for i, v in enumerate(values):
        ax.text(i, v + 0.12, f"{v:g}万", ha="center", fontsize=9)
    ax.set_ylabel("最大承载量（万人）")
    ax.set_ylim(0, 10)
    ax.set_title("图1  主要景区已公布的最大承载量（口径与年份不同，不可直接加总）", fontsize=11.5, pad=10)
    ax.text(0.0, -0.22, "注：长白山为2015年国家5A核定的日/瞬时承载量；龙湾、五女峰等为吉林省旅游局A级景区清单数值。2025年长白山执行日承载约4万人（北2.5万、西1.3万、南0.2万—0.4万）。",
            transform=ax.transAxes, fontsize=7.6, color=GRAY)
    _style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart1_capacity.png"), dpi=200)
    plt.close(fig)


def chart_visitors():
    years = ["2023", "2024", "2025"]
    cbs = [274.77, 340.88, 367.73]
    th = [1693.62, 2530, 3051.82]  # 2024为按2025年公报增速回推
    fig, ax1 = plt.subplots(figsize=(8.4, 4.4))
    ax1.plot(years, cbs, marker="o", color=NAVY, lw=2.2, label="长白山主景区（万人次）")
    cbs_off = [10, 16, 10]
    for x, v, dy in zip(years, cbs, cbs_off):
        ax1.text(x, v + dy, f"{v:.0f}", ha="center", color=NAVY, fontsize=9)
    ax1.set_ylabel("长白山主景区接待（万人次）", color=NAVY)
    ax1.set_ylim(200, 430)
    ax2 = ax1.twinx()
    ax2.plot(years, th, marker="s", color=AMBER, lw=2.2, label="通化市国内游客（万人次）")
    th_off = [70, -160, 70]
    for x, v, dy in zip(years, th, th_off):
        ax2.text(x, v + dy, f"{v:.0f}", ha="center", color=AMBER, fontsize=9)
    ax2.set_ylabel("通化市国内游客（万人次）", color=AMBER)
    ax2.set_ylim(1200, 3600)
    ax1.set_title("图2  长白山主景区与通化市接待量（2023—2025）", fontsize=12, pad=10)
    ax1.text(0.0, -0.18, "注：通化2024年统计公报未列旅游数据，图中2530万为按2025年公报增速20.6%回推，仅供对照。通化口径含本地及一日游，与景区检票口径不同。",
             transform=ax1.transAxes, fontsize=7.6, color=GRAY)
    _style(ax1)
    ax2.spines["top"].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart2_visitors.png"), dpi=200)
    plt.close(fig)


def chart_spend():
    labels = ["通化\n2023", "通化\n2025", "长白山全域\n2024", "长白山全域\n2025", "延吉\n2025", "通化国庆\n2025"]
    # 收入/人次，单位元
    values = [
        round(291.92e8 / 1693.62e4),
        round(328.1e8 / 3051.82e4),
        round(136.24e8 / 1028.41e4),
        round(186.05e8 / 1201.61e4),
        round(169.8e8 / 1160e4),
        round(14.98e8 / 296.09e4),
    ]
    colors = [AMBER, AMBER, NAVY, NAVY, TEAL, RED]
    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ax.bar(labels, values, color=colors, width=0.62)
    for i, v in enumerate(values):
        ax.text(i, v + 25, f"{v}", ha="center", fontsize=9)
    ax.set_ylabel("旅游收入 ÷ 接待人次（元）")
    ax.set_ylim(0, 2100)
    ax.set_title("图4  按公开总量折算的人均旅游花费（口径不同，只作量级对照）", fontsize=11.5, pad=10)
    ax.text(0.0, -0.20, "注：通化、长白山全域、延吉的统计口径与是否含一日游并不相同。通化2025年人次增速高于收入增速，折算人均花费下降。国庆人均约506元，含大量本地及短途游客。",
            transform=ax.transAxes, fontsize=7.6, color=GRAY)
    _style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart3_spend.png"), dpi=200)
    plt.close(fig)


def chart_revenue_mix():
    labels = ["旅游客运", "酒店", "旅行社", "其他"]
    y2024 = [5.38, 1.40, 0.30, 0.36]
    y2025 = [5.20, 1.62, 0.59, 0.47]
    import numpy as np
    x = np.arange(len(labels))
    w = 0.34
    fig, ax = plt.subplots(figsize=(7.8, 4.2))
    ax.bar(x - w / 2, y2024, width=w, label="2024", color="#93c5fd")
    ax.bar(x + w / 2, y2025, width=w, label="2025", color=NAVY)
    for i, (a, b) in enumerate(zip(y2024, y2025)):
        ax.text(i - w / 2, a + 0.08, f"{a:.2f}", ha="center", fontsize=8.5)
        ax.text(i + w / 2, b + 0.08, f"{b:.2f}", ha="center", fontsize=8.5)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("营业收入（亿元）")
    ax.set_ylim(0, 6.6)
    ax.set_title("图5  长白山旅游股份收入构成（2024—2025）", fontsize=12, pad=10)
    ax.legend(frameon=False)
    ax.text(0.0, -0.18, "注：旅游客运含环保车、倒站车等，是公司主业；景区门票本身不在该公司收入中单列。2025年客运收入同比下降3.26%。",
            transform=ax.transAxes, fontsize=7.6, color=GRAY)
    _style(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart4_revenue.png"), dpi=200)
    plt.close(fig)


def chart_holiday():
    labels = ["2024春节", "2024五一", "2025春节", "2025五一", "2025国庆", "2026春节", "2026五一"]
    visits = [90.89, 103.75, 109.62, 136.39, 296.09, 147.73, 160.01]
    spend = [8.73, 7.94, 8.67, 8.28, 14.98, 16.45, 9.77]
    import numpy as np
    x = np.arange(len(labels))
    fig, ax1 = plt.subplots(figsize=(8.8, 4.4))
    ax1.bar(x, visits, color=BLUE, width=0.55, label="接待人次（万）")
    ax1.set_ylabel("接待人次（万）")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.5)
    ax2 = ax1.twinx()
    ax2.plot(x, spend, color=AMBER, marker="o", lw=2, label="旅游花费（亿元）")
    ax2.set_ylabel("旅游花费（亿元）")
    ax1.set_title("图3  通化市重点假期接待人次与旅游花费", fontsize=12, pad=10)
    ax1.text(0.0, -0.18, "注：2024年及以前部分假期为文旅部门测算，2025年起多为银联商务测算，同比只作参考。2024年国庆全市总量未查到。",
             transform=ax1.transAxes, fontsize=7.6, color=GRAY)
    _style(ax1)
    ax2.spines["top"].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart5_holiday.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    chart_capacity()
    chart_visitors()
    chart_spend()
    chart_revenue_mix()
    chart_holiday()
    print("ok", sorted(os.listdir(OUT)))
    print("per capita", [round(291.92e8 / 1693.62e4), round(328.1e8 / 3051.82e4),
                         round(136.24e8 / 1028.41e4), round(186.05e8 / 1201.61e4),
                         round(169.8e8 / 1160e4), round(14.98e8 / 296.09e4)])
