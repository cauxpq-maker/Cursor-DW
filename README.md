# Cursor-DW

研究报告仓库。

## 报告

- `report/2026年中国暑期旅游市场分析报告.pdf`：2026年中国暑期旅游市场分析
- `report/compute-center/算力中心建设模式与布局战略研究报告.pdf`：算力中心建设模式、全球与中国布局、东数西算、需求预测、水下与太空算力，以及东北选址建议
- `report/compute-center/compute-center-strategy-report.pdf`：同上报告的英文文件名副本，便于下载

重新生成算力报告：

```bash
python3 report/compute-center/charts.py
google-chrome --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="report/compute-center/算力中心建设模式与布局战略研究报告.pdf" \
  "file://$PWD/report/compute-center/report.html"
```
