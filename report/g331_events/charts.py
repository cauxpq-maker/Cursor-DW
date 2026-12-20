# -*- coding: utf-8 -*-
"""《吉林省G331沿线近三年体育赛事盘点与城市对比报告》图表"""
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


def chart1_season():
    """本报告收录的G331沿线主要赛事按季节分布（场次）"""
    seasons = ["春季\n(3-5月)", "夏季\n(6-8月)", "秋季\n(9-11月)", "冬季\n(12-2月)"]
    vals = [0, 15, 13, 2]
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    bars = ax.bar(seasons, vals, color=[GREEN, RED, AMBER, BLUE], width=0.55)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.4, str(v), ha="center", fontsize=11)
    ax.set_ylabel("收录赛事场次（场）")
    ax.set_ylim(0, 18)
    ax.set_title("图1  G331吉林段收录主要赛事的季节分布（2024-2026年，共30场）", fontsize=11.5, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "来源：本报告表2-1赛事清单统计；冬季含跨年雪季赛事，白山市松花江滑冰挑战赛在靖宇县（非沿线）未计入",
             fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(OUT, "chart1_season.png"), dpi=200)
    plt.close(fig)


def chart2_city():
    """按举办地统计收录赛事场次"""
    cities = ["集安", "长白山\n保护区", "临江", "和龙", "通化\n市区", "珲春", "江源", "长白县", "图们"]
    vals = [8, 4, 4, 3, 3, 3, 2, 2, 1]
    fig, ax = plt.subplots(figsize=(8.2, 3.9))
    colors = [BLUE if c in ("集安", "通化\n市区") else GRAY for c in cities]
    bars = ax.bar(cities, vals, color=colors, width=0.6)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.15, str(v), ha="center", fontsize=10)
    ax.set_ylabel("收录赛事场次（场）")
    ax.set_ylim(0, 10)
    ax.set_title("图2  G331吉林段收录主要赛事的举办地分布（2024-2026年，共30场）", fontsize=11.5, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "来源：本报告表2-1；蓝色为通化市辖区（集安、通化市区）。抚松万达森氧跑、靖宇滑冰赛未计入沿线",
             fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(OUT, "chart2_city.png"), dpi=200)
    plt.close(fig)


def chart3_scale():
    """旗舰路跑赛事规模对比"""
    labels = ["长春马拉松\n2026", "吉林市马拉松\n2026", "沈阳马拉松\n2026", "和龙半程马拉松\n2025",
              "锦州马拉松\n2025(报名)", "通化边境欢乐跑\n2026", "长白山边境马拉松\n2024", "集安边境马拉松\n2025"]
    vals = [35000, 30000, 22000, 10000, 9975, 4000, 3000, 2500]
    colors = [GRAY, GRAY, GRAY, BLUE, GRAY, BLUE, BLUE, BLUE]
    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    y = list(range(len(labels)))[::-1]
    ax.barh(y, vals, color=colors, height=0.62)
    for yi, v in zip(y, vals):
        ax.text(v + 400, yi, f"{v:,}", va="center", fontsize=9.5)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5)
    ax.set_xlabel("参赛（或报名）人数（人）")
    ax.set_xlim(0, 41000)
    ax.set_title("图3  旗舰路跑赛事规模对比：G331沿线（蓝）与对标城市（灰）", fontsize=11.5, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "来源：各赛事官方或主流媒体报道，详见正文；锦州为报名人数，其余为参赛人数", fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(OUT, "chart3_scale.png"), dpi=200)
    plt.close(fig)


def chart4_events_count():
    """城市年度赛事数量对比（官方口径，注意口径差异）"""
    labels = ["长春\n2024竞技比赛", "长春\n2025竞技比赛", "沈阳\n2024大型赛事", "沈阳\n2025国际+国家级",
              "锦州\n2025省级以上", "白山\n2024", "白山\n2026计划", "集安\n2025", "延边州\n2025计划"]
    vals = [802, 121, 30, 29, 6, 40, 70, 34, 55]
    fig, ax = plt.subplots(figsize=(8.8, 4.2))
    bars = ax.bar(labels, vals, color=[GRAY] * 5 + [BLUE] * 4, width=0.6)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 12, str(v), ha="center", fontsize=9.5)
    ax.set_ylabel("赛事数量（项/场，官方口径）")
    ax.set_ylim(0, 900)
    ax.set_title("图4  各城市年度赛事数量（官方公布口径，统计范围不同，仅作量级参考）", fontsize=11, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "来源：长春/沈阳/锦州统计公报，白山/集安政府工作报告，延边州体育局；口径差异见正文表5-1",
             fontsize=7.5, color=GRAY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(OUT, "chart4_counts.png"), dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    chart1_season(); chart2_city(); chart3_scale(); chart4_events_count()
    print("ok", sorted(os.listdir(OUT)))
