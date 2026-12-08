# 00 · 项目上下文 〔本项目活记忆 · AI 维护〕

> **作用**:这是项目的“身份档案”。AI 接管项目时先读这里,了解项目目标、技术栈、目录、部署取值。
> **更新时机**:架构、技术栈、目录结构、端口、部署目录、重要约束变化时更新。

---

## 1. 项目是什么

- **项目名称**:`BankDataAnalysis`（银行营销数据分析与认购预测系统）
- **一句话目标**:基于银行客户营销数据，提供交互式数据分析看板与离线训练驱动的在线认购预测 Web 应用，并通过完整 CI/CD 流水线实现自动化质量门禁与容器化部署。
- **使用者/受益者**:银行营销分析师、客户经理与项目开发者；帮助分析客户定期存款认购规律，并通过结构化点选实时预测客户认购意向。
- **核心功能**:
  - **数据分析交互页面**:支持加载银行营销数据，展示核心 KPI、多维条件筛选（职业、年龄、婚姻、教育、月份等）及特征与认购转化率的交互式可视化分析。
  - **离线训练与在线预测系统**:基于训练集离线训练二分类预测模型并持久化；前端通过点选/滑块等结构化控件输入客户与宏观经济特征，实时返回“是否会认购”预测结果及认购概率。
- **输入/数据**:
  - 来源:天池公开数据集（`https://tianchi.aliyun.com/dataset/209107`），本地路径 `data/`。
  - 规模与结构:
    - `data/train.csv`（约 2.83 MB，22,500 条记录，22 列，含目标列 `subscribe`：`yes`/`no`）。
    - `data/test.csv`（约 0.92 MB，7,500 条记录，21 列，不含 `subscribe`）。
    - 特征涵盖客户基础属性（`age`, `job`, `marital`, `education`, `default`, `housing`, `loan`）、营销活动属性（`contact`, `month`, `day_of_week`, `duration`, `campaign`, `pdays`, `previous`, `poutcome`）及宏观经济指标（`emp_var_rate`, `cons_price_index`, `cons_conf_index`, `lending_rate3m`, `nr_employed`）。
  - 敏感性与 Git 策略:公开脱敏教学数据集（总计约 3.7 MB），**纳入 Git 版本控制**以保证 CI runner 与 Docker 构建可直接读取；离线训练产出的模型文件（`models/*.joblib`）**不进 Git**，由训练脚本或 Docker 构建阶段自动生成。

## 2. 技术栈

| 层 | 选型 | 理由 |
|---|---|---|
| 语言/运行时 | Python 3.11 | 用户指定版本，生态稳定、类型与性能兼具 |
| Web/UI 框架 | Streamlit | 用户指定；原生支持数据可视化交互、点选式输入表单及 `/_stcore/health` 健康检查 |
| 数据处理与建模 | pandas / scikit-learn / joblib / plotly | 轻量成熟，适合表格特征工程、二分类离线训练与交互图表展示 |
| 测试 | pytest + pytest-cov | 用户指定；支持单元测试与覆盖率门禁检查 |
| 格式/静态检查 | ruff | 用户指定；集格式化与 lint 检查于一体，CI 快速执行 |
| 打包/运行 | Docker | 用户指定；容器内固定暴露 8004 端口，环境一致可复现 |
| CI/CD | GitHub Actions | 通用、可视化、配合 SSH + Docker 实现自动测试与自动部署 |

## 3. 目录地图

```text
BankDataAnalysis/
├── standards/                 # AI 项目记忆与通用规范
├── data/                      # 银行营销数据集（train.csv, test.csv，纳入 Git）
├── src/                       # 核心业务模块（数据处理、离线训练、在线推理）
│   ├── __init__.py
│   ├── data_loader.py         # 数据加载、字段校验、筛选与统计聚合
│   ├── trainer.py             # 特征工程、离线模型训练、评估门禁与持久化
│   └── predictor.py           # 模型加载、点选特征构造与认购预测推理
├── app.py                     # Streamlit Web 应用主入口（数据分析页 + 在线预测页）
├── models/                    # 离线训练模型产物目录（不进 Git，运行时/构建时生成）
├── tests/                     # 单元测试与门禁测试
│   ├── test_data_loader.py
│   ├── test_trainer.py
│   └── test_predictor.py
├── requirements.txt           # 生产运行依赖
├── requirements-dev.txt       # 本地/CI 开发与检查依赖（pytest, pytest-cov, ruff 等）
├── pyproject.toml             # ruff（行宽 100）与 pytest/coverage 配置
├── Dockerfile                 # 基于 python:3.11-slim，构建时运行离线训练，暴露 8004
├── .dockerignore
├── .gitignore
├── .github/workflows/
│   ├── ci.yml                 # PR / push 触发：ruff + pytest + cov + 模型门禁 + docker build
│   └── cd.yml                 # main 合并触发：SSH 部署 + 8004 端口启动 + 健康检查
└── README.md
```

> 新增目录前先更新本节,避免项目越做越散。

## 4. 质量门槛

| 类型 | 本项目标准 |
|---|---|
| 格式检查 | `ruff format --check .` |
| 静态检查 | `ruff check .` |
| 单元测试 | `pytest` |
| 覆盖率 | `pytest --cov=src --cov-fail-under=80`（`src/` 核心逻辑覆盖率 >= 80%） |
| 构建 | CI 中 `docker build` 成功，容器运行后 `/_stcore/health` 返回 200 |
| 业务/模型指标 | 离线模型验证集 `ROC-AUC >= 0.75`（通过门禁命令 `python -m src.trainer --check-auc` 与测试校验） |

## 5. 不变约束

- 密钥、密码、私钥、Token **绝不写进代码或文档**，只进 GitHub Secrets / 环境变量。
- `data/` 公开教学数据集入库；`models/` 训练产物、虚拟环境与缓存文件通过 `.gitignore` 排除，不进 Git。
- `main` 分支受保护，日常开发必须严格遵循 `06-ai-collab-protocol.md` 的六步交付流程（feature 分支 + PR + 人工 Review 合并）。
- CI 红灯不合并；合并动作由人类完成，AI 绝不自行合并 PR；分支默认保留。

## 6. 部署/CI 占位符取值

> `guides/` 和 workflow 里的通用占位符,在本项目里的真实值只写这里。

| 占位符 | 本项目取值 | 说明 |
|---|---|---|
| `<APP>` | `bank-data-analysis` | 应用名 / Docker 镜像名 / 容器名 |
| `<DEPLOY_DIR>` | `$HOME/bank-data-analysis` | 服务器部署目录（使用当前 SSH 用户家目录，避免非 root 用户 `/opt` 无写权限） |
| `<PORT>` | `8004` | 主服务端口与容器内监听端口（用户指定 8004） |
| `<PORT_MAX>` | `8014` | 主机端口占用时的自动回退上限（预留区间 8004~8014） |
| `<PYVER>` | `3.11` | Python 运行时版本 |
| `<HEALTHCHECK>` | `/_stcore/health` | Streamlit 内置健康检查路径 |
| `<SSH_USER>` | `<待确认: 如 root 或 deploy>` | 部署目标服务器登录用户（同时配入 GitHub Secret `SSH_USER`） |
| `<SSH_HOST>` | `<待确认: 服务器公网 IP 或域名>` | 部署目标服务器地址（同时配入 GitHub Secret `SSH_HOST`） |
