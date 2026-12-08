# BankDataAnalysis

基于银行营销数据集（[天池数据集 209107](https://tianchi.aliyun.com/dataset/209107)）构建的交互式数据分析与客户认购意愿在线预测 Web 应用。

## 核心功能

1. **数据分析交互页面**：银行营销数据概览、多维条件筛选与认购转化率可视化分析。
2. **离线训练与在线预测系统**：基于训练集离线训练二分类预测模型，前端通过点选形式输入客户与营销特征，实时预测客户是否会认购定期存款。

## 技术栈

- Python 3.11 / Streamlit
- pandas / scikit-learn / plotly
- pytest / ruff / Docker（服务端口 `8004`） / GitHub Actions CI/CD

> 当前处于仓库初始化引导阶段，开发进展与规范详见 [`standards/PROGRESS.md`](standards/PROGRESS.md)。
