# -*- coding: utf-8 -*-
"""生成《算力中心建设模式与布局战略研究报告》图表。"""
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

NAVY = "#0b2a5b"
BLUE = "#2563eb"
TEAL = "#0f766e"
AMBER = "#d97706"
RED = "#dc2626"
GRAY = "#64748b"
LIGHT = "#93c5fd"


def _save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=200)
    plt.close(fig)


def chart_global_capacity():
    """图1：全球数据中心供给与需求展望。"""
    labels = ["2025需求\n(McKinsey)", "2026末供给\n(BCG)", "2030供给\n(JLL)", "2030需求\n(McKinsey基准)"]
    values = [82, 105, 200, 219]
    colors = [GRAY, BLUE, TEAL, AMBER]
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    bars = ax.bar(labels, values, color=colors, width=0.62)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + 4, f"{v} GW", ha="center", fontsize=10)
    ax.set_ylabel("容量（GW）")
    ax.set_ylim(0, 260)
    ax.set_title("图1  全球数据中心容量：供给扩张仍赶不上需求", fontsize=12, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.text(
        0.0,
        -0.22,
        "注：各机构口径不同，柱高用于刻画量级与缺口方向，不宜直接相减。来源：McKinsey、BCG、JLL，2026。",
        transform=ax.transAxes,
        fontsize=8,
        color=GRAY,
    )
    _save(fig, "chart1_global_capacity.png")


def chart_china_compute():
    """图2：中国智能算力规模。"""
    labels = ["2021", "2025年底", "2026年6月", "2026年9月", "2030规划"]
    # 万P：159 EFLOPS=15.9万P；1590=159万P；2185=218.5万P；2592=259.2万P；9800=980万P
    values = [15.9, 159, 218.5, 259.2, 980]
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    colors = [LIGHT, BLUE, BLUE, TEAL, NAVY]
    bars = ax.bar(labels, values, color=colors, width=0.62)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + 18, f"{v:g}", ha="center", fontsize=10)
    ax.set_ylabel("智能算力（万 PFLOPS，FP16）")
    ax.set_ylim(0, 1150)
    ax.set_title("图2  中国智能算力：五年规划要求再上台阶", fontsize=12, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.text(
        0.0,
        -0.18,
        "来源：国家数据局、工信部、第一财经等公开数据；1 EFLOPS = 1000 PFLOPS。",
        transform=ax.transAxes,
        fontsize=8,
        color=GRAY,
    )
    _save(fig, "chart2_china_compute.png")


def chart_regional_share():
    """图3：2026年6月四大区域智算占比。"""
    labels = ["东部", "西部", "中部", "东北"]
    values = [55.9, 32.6, 10.6, 0.9]
    colors = [NAVY, TEAL, BLUE, RED]
    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    bars = ax.barh(labels[::-1], values[::-1], color=colors[::-1], height=0.55)
    for b, v in zip(bars, values[::-1]):
        ax.text(v + 0.8, b.get_y() + b.get_height() / 2, f"{v}%", va="center", fontsize=11)
    ax.set_xlim(0, 70)
    ax.set_xlabel("占全国智能算力比重（%）")
    ax.set_title("图3  2026年6月四大区域智能算力占比：东北不足1%", fontsize=12, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "chart3_regional_share.png")


def chart_utilization():
    """图4：智算利用率分层。"""
    labels = ["头部云厂商\n专属集群", "省会中型\n公共中心", "三四线\n小型集群", "全国智算\n平均使用率"]
    # 区间取中值作示意，并在标签注明区间
    lows = [75, 25, 10, 30]
    highs = [98, 40, 22, 30]
    mids = [(a + b) / 2 for a, b in zip(lows, highs)]
    fig, ax = plt.subplots(figsize=(8.4, 4.5))
    bars = ax.bar(labels, mids, color=[TEAL, BLUE, AMBER, RED], width=0.58)
    notes = ["75%–98%", "25%–40%", "10%–22%", "约30%"]
    for b, n, hi in zip(bars, notes, highs):
        ax.text(b.get_x() + b.get_width() / 2, hi + 2.5, n, ha="center", fontsize=10)
    ax.set_ylabel("GPU / 算力使用率（%）")
    ax.set_ylim(0, 115)
    ax.axhline(65, color=GRAY, ls="--", lw=0.9)
    ax.text(3.45, 67, "上架率基准约65%", ha="right", fontsize=8, color=GRAY)
    ax.set_title("图4  上架不等于在用：智算利用率显著分层", fontsize=12, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.text(
        0.0,
        -0.22,
        "来源：和坤经济笔记整理亿欧智库、浪潮人工智能研究院等；柱高取区间中值，标签为原文区间。",
        transform=ax.transAxes,
        fontsize=8,
        color=GRAY,
    )
    _save(fig, "chart4_utilization.png")


def chart_iea_power():
    """图5：IEA 全球数据中心用电情景。"""
    years = [2024, 2030, 2035]
    base = [415, 945, 1200]
    liftoff = [415, 1250, 1700]
    headwind = [415, 650, 700]
    fig, ax = plt.subplots(figsize=(8.2, 4.5))
    ax.plot(years, liftoff, marker="o", color=AMBER, lw=2, label="加速情景 Lift-Off")
    ax.plot(years, base, marker="o", color=NAVY, lw=2.2, label="基准情景 Base")
    ax.plot(years, headwind, marker="o", color=GRAY, lw=2, label="逆风情景 Headwinds")
    ax.set_xticks(years)
    ax.set_ylabel("用电量（TWh）")
    ax.set_title("图5  IEA：全球数据中心用电到2035年情景区间为700–1700 TWh", fontsize=11.5, pad=10)
    ax.legend(frameon=False, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(300, 1900)
    ax.text(
        0.0,
        -0.18,
        "来源：IEA, Energy and AI (2025)。2030、2035年加速/逆风情景取报告图示约数。",
        transform=ax.transAxes,
        fontsize=8,
        color=GRAY,
    )
    _save(fig, "chart5_iea_power.png")


def chart_site_scores():
    """图6：东北候选地点综合评分（本报告评估，满分10）。"""
    labels = [
        "哈尔滨平房/哈南",
        "吉林白城",
        "大连庄河—长海",
        "长春都市圈",
        "阜新—朝阳",
        "大庆",
        "齐齐哈尔",
        "牡丹江林口",
    ]
    # 电力、气候、网络、需求、政策、工程成熟度的综合，报告正文有分项
    scores = [8.6, 8.4, 7.8, 7.6, 7.5, 7.3, 7.0, 6.8]
    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    y = list(range(len(labels)))
    ax.barh(y, scores, color=NAVY, height=0.58)
    for yi, v in zip(y, scores):
        ax.text(v + 0.08, yi, f"{v:.1f}", va="center", fontsize=10)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 10)
    ax.set_xlabel("综合适宜度（10分制，本报告评估）")
    ax.set_title("图6  东北地区算力中心候选地点综合适宜度", fontsize=12, pad=10)
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "chart6_site_scores.png")


if __name__ == "__main__":
    chart_global_capacity()
    chart_china_compute()
    chart_regional_share()
    chart_utilization()
    chart_iea_power()
    chart_site_scores()
    print("charts generated:", sorted(os.listdir(OUT)))
