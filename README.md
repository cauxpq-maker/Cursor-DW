# Cursor-DW

文旅专题报告。

## 报告

- `report/2026年中国暑期旅游市场分析报告.pdf`：2026年中国暑期旅游市场分析。
- `report/g331-events/吉林省G331沿线近三年体育赛事盘点与城市对比报告.pdf`：G331吉林段2023—2025年体育赛事，并与长春、沈阳、吉林市、锦州对照。
- `report/tonghua-capacity/通化周边自然保护地生态容量与客流收入分析报告.pdf`：长白山、龙湾、五女峰等承载量，通化近三年客流收入，以及热点景区溢出与城市配套。

重新生成：

```bash
python3 report/g331-events/charts.py
python3 report/tonghua-capacity/charts.py
```

再用 WeasyPrint 将对应目录中的 `report.html` 转为 PDF。
