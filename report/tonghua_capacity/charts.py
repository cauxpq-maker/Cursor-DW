# -*- coding: utf-8 -*-
"""《通化周边自然保护地生态容量与景区经营专项报告》图表"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

font_manager.fontManager.addfont("/usr/share/fonts/truetype/wqy/wqy-microhei.ttc")
plt.rcParams["font.family"] = "WenQuanYi Micro Hei"
plt.rcParams["axes.unicode_minus"] = False

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "charts")
os.makedirs(OUT, exist_ok=True)
BLUE, RED, GRAY, AMBER, GREEN = "#2563eb", "#dc2626", "#64748b", "#f59e0b", "#059669"


def chart1_capacity():
    labels = ["长白山\n北景区", "长白山\n西景区", "龙湾群\n(2020口径)", "望天鹅\n(长白县)", "白鸡峰\n(通化)", "杨靖宇\n烈士陵园",
              "五女峰\n(2015口径)", "振国壹号\n庄园", "高句丽\n文物景区"]
    vals = [2.5, 1.3, 2.0, 1.0, 2.0, 0.48, 0.35, 0.25, 0.236]
    colors = [RED, RED, BLUE, GRAY, BLUE, BLUE, BLUE, BLUE, BLUE]
    fig, ax = plt.subplots(figsize=(8.8, 4.2))
    bars = ax.bar(labels, vals, color=colors, width=0.6)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.04, f"{v:g}", ha="center", fontsize=9.5)
    ax.set_ylabel("最大承载量（万人/日）")
    ax.set_ylim(0, 2.9)
    ax.set_title("图1  长白山与通化周边主要景区最大承载量对比", fontsize=11.5, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.005, "来源：吉林省文旅厅2020年公告、吉林省旅游局2015年公布数据；长白山西景区2025年另有1.5万人口径，南景区0.2-0.4万未列入",
             fontsize=7.2, color=GRAY)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(os.path.join(OUT, "chart1_capacity.png"), dpi=200)
    plt.close(fig)


def chart2_cbs_flow():
    years = ["2023", "2024", "2025", "2026\n(1-9月)"]
    scenic = [274.78, 340.88, 367.73, 342.15]
    region = [None, 1028.41, 1201.61, None]
    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    x = range(len(years))
    ax.bar([i - 0.18 for i in x], scenic, width=0.36, color=RED, label="长白山主景区接待游客")
    ax.bar([i + 0.18 for i in x], [r or 0 for r in region], width=0.36, color=BLUE, label="长白山全域接待游客")
    for i, v in enumerate(scenic):
        ax.text(i - 0.18, v + 20, f"{v:g}", ha="center", fontsize=9)
    for i, r in enumerate(region):
        if r:
            ax.text(i + 0.18, r + 20, f"{r:g}", ha="center", fontsize=9)
        else:
            ax.text(i + 0.18, 20, "未找到", ha="center", fontsize=8, color=GRAY)
    ax.set_xticks(list(x))
    ax.set_xticklabels(years)
    ax.set_ylabel("接待游客（万人次）")
    ax.set_ylim(0, 1400)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    ax.set_title("图2  长白山主景区与全域接待游客量（2023-2026年）", fontsize=11.5, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.005, "来源：长白山保护开发区统计公报/官网、吉林省政府网；2026年为主景区1-9月累计", fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(os.path.join(OUT, "chart2_cbs_flow.png"), dpi=200)
    plt.close(fig)


def chart3_tonghua():
    years = ["2023", "2024\n(政府报告)", "2025\n(统计公报)", "2025\n(政府报告)", "2026上半年"]
    visits = [1693.62, 2000, 3051.82, 2800, 1536.57]
    spend = [291.92, 320, 328.1, 350, 190.29]
    fig, ax1 = plt.subplots(figsize=(8.0, 4.1))
    x = range(len(years))
    ax1.bar([i - 0.18 for i in x], visits, width=0.36, color=BLUE, label="接待游客（万人次，左轴）")
    ax2 = ax1.twinx()
    ax2.bar([i + 0.18 for i in x], spend, width=0.36, color=AMBER, label="旅游收入/花费（亿元，右轴）")
    for i, v in enumerate(visits):
        ax1.text(i - 0.18, v + 40, f"{v:g}", ha="center", fontsize=8.5)
    for i, v in enumerate(spend):
        ax2.text(i + 0.18, v + 5, f"{v:g}", ha="center", fontsize=8.5)
    ax1.set_xticks(list(x))
    ax1.set_xticklabels(years, fontsize=9)
    ax1.set_ylabel("接待游客（万人次）")
    ax2.set_ylabel("旅游收入/花费（亿元）")
    ax1.set_ylim(0, 3600)
    ax2.set_ylim(0, 420)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, frameon=False, fontsize=9, loc="upper left")
    ax1.set_title("图3  通化市接待游客与旅游收入（不同口径并列，2024为“超”数）", fontsize=11.5, pad=10)
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)
    fig.text(0.01, 0.005, "来源：通化市统计公报（不含梅河口）、通化市政府工作报告、通化日报（银联商务测算）", fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(os.path.join(OUT, "chart3_tonghua.png"), dpi=200)
    plt.close(fig)


def chart4_revenue_mix():
    labels = ["旅游客运\n(景区交通)", "酒店", "旅行社", "其他业务"]
    v2024 = [53753.47, 13969.91, 2980.13, 3628.97]
    v2025 = [51999.55, 16161.51, 5872.47, 4744.86]
    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    x = range(len(labels))
    ax.bar([i - 0.18 for i in x], [v / 1e4 for v in v2024], width=0.36, color=GRAY, label="2024年")
    ax.bar([i + 0.18 for i in x], [v / 1e4 for v in v2025], width=0.36, color=BLUE, label="2025年")
    for i in x:
        ax.text(i - 0.18, v2024[i] / 1e4 + 0.6, f"{v2024[i]/1e4:.2f}", ha="center", fontsize=8.5)
        ax.text(i + 0.18, v2025[i] / 1e4 + 0.6, f"{v2025[i]/1e4:.2f}", ha="center", fontsize=8.5)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=9.5)
    ax.set_ylabel("营业收入（亿元）")
    ax.set_ylim(0, 6.5)
    ax.legend(frameon=False, fontsize=9)
    ax.set_title("图4  长白山旅游股份分业务营业收入（2024-2025年）", fontsize=11.5, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.005, "来源：长白山旅游股份有限公司2025年年度报告；门票收入归长白山管委会，不在公司报表内", fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(os.path.join(OUT, "chart4_revenue_mix.png"), dpi=200)
    plt.close(fig)


def chart5_percapita():
    labels = ["吉林省\n2025", "长白山全域\n2025", "长白山全域\n2024", "延吉\n2025", "通化\n2025(公报)", "通化\n2025(政府报告)", "通化\n2026上半年"]
    spend = [7304e8, 186.05e8, 136.24e8, 169.80e8, 328.1e8, 350e8, 190.29e8]
    visits = [46716.10e4, 1201.61e4, 1028.41e4, 1159e4, 3051.82e4, 2800e4, 1536.57e4]
    vals = [s / v for s, v in zip(spend, visits)]
    colors = [GRAY, RED, RED, GREEN, BLUE, BLUE, BLUE]
    fig, ax = plt.subplots(figsize=(8.8, 4.1))
    bars = ax.bar(labels, vals, color=colors, width=0.58)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 25, f"{v:.0f}", ha="center", fontsize=9.5)
    ax.set_ylabel("人均每次出游花费（元/人次，测算值）")
    ax.set_ylim(0, 1900)
    ax.set_title("图5  人均每次出游花费对比（旅游收入或花费 ÷ 接待游客人次）", fontsize=11.5, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.005, "来源：据各地官方公布的游客人次与收入/花费测算；口径不同（收入、综合收入、花费），仅作量级比较", fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(os.path.join(OUT, "chart5_percapita.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    chart1_capacity(); chart2_cbs_flow(); chart3_tonghua(); chart4_revenue_mix(); chart5_percapita()
    print("ok", sorted(os.listdir(OUT)))
