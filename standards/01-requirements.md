# 01 · 需求 / 活 PRD 〔本项目活记忆 · AI 维护〕

> **作用**:这是本项目唯一的需求文档。所有新功能、缺陷、技术债都追加到这里,不要另起多个 PRD 文件。
> **更新时机**:每次有新需求、需求变更、验收标准变化时更新。

---

## 1. 需求来源

| 类型 | 来源 | 进入方式 |
|---|---|---|
| 功能需求 Feature | 用户 / 老师 / 产品 / 客户 | 写成用户故事 |
| 缺陷 Bug | 测试 / 线上日志 / 用户反馈 | 写复现步骤和期望结果 |
| 技术债 Tech Debt | 开发 / Review / CI/CD 故障 | 写影响和修复目标 |

---

## 2. Issue 生命周期

| 阶段 | 状态 | 动作 |
|---|---|---|
| 提出 | Open | 写清场景、目标、验收标准 |
| 排期 | Backlog / Todo | 决定优先级和负责人 |
| 开发 | In Progress | 从 main 开 feature 分支 |
| 评审 | In Review | 提 PR,等待 CI 和 Review |
| 合并 | Done | PR 合并 main,自动关闭 Issue |
| 验收 | Verified | 按验收标准确认 |

**追踪规则**:分支名带 Issue 号,PR 描述写 `closes #<编号>`。

---

## 3. 用户故事模板

```text
### US-<编号> <一句话标题> · 状态: Backlog
作为 <角色>,
我想要 <能力>,
以便 <价值>。

验收标准:
- AC1: Given <前提>,When <动作>,Then <可验证结果>。
- AC2: <补充标准>

技术备注:
- <可选:约束、边界、风险>
```

---

## 4. 需求清单

### US-1 初始化项目工程化与 CI/CD 流水线 · 状态: Backlog

作为 **项目开发者**,
我想要 项目具备标准化的 Python 3.11 工程结构、依赖拆分、Docker 容器配置以及 GitHub Actions CI/CD 流水线,
以便 后续每个业务模块都能通过自动化的代码检查、测试门禁并自动部署到 8004 端口。

验收标准:
- AC1: Given 已创建 GitHub 仓库且 `main` 仅有最小引导提交,When 开发者从 `main` 切出 feature 分支完成工程骨架提交并发起 PR,Then 不直接 push `main`,PR 描述符合规范。
- AC2: Given 代码提交或发起针对 `main` 的 PR,When 触发 GitHub Actions CI,Then 流水线自动执行 `ruff format --check .`、`ruff check .`、`pytest --cov=src --cov-fail-under=80`、模型指标门禁及 `docker build` 检查并全部通过。
- AC3: Given PR 在 CI 全绿且经人工 Review 合并到 `main`,When 触发 CD 流水线,Then runner 通过 GitHub Secrets（`SSH_PRIVATE_KEY`/`SSH_HOST`/`SSH_USER`）自动部署容器到 `8004` 端口（或 `8004~8014` 空闲回退端口），并验证 `http://localhost:<PORT>/_stcore/health` 返回正常。
- AC4: Given 每个工程步骤完成,When 会话或模块推进时,Then 同步更新 `standards/PROGRESS.md`。

技术备注:
- 本地不强制安装 Docker，本地自检聚焦格式、静态检查、测试覆盖率与模型门禁；`docker build` 在 CI 与 CD 阶段执行。

---

### US-2 银行营销数据加载与交互式分析页面 · 状态: Backlog

作为 **银行营销分析师**,
我想要 在 Web 应用的数据分析交互页面中浏览数据集概览并按客户属性与营销维度动态筛选与可视化分析,
以便 直观洞察不同客户群体及营销策略对定期存款认购（`subscribe`）转化率的影响。

验收标准:
- AC1: Given `data/train.csv` 数据就绪,When 用户打开 Web 应用的「数据分析」页面,Then 页面正确展示数据总样本数（22,500）、整体认购率（`yes` 占比）以及特征统计摘要。
- AC2: Given 用户位于「数据分析」页面,When 用户通过侧边栏或页面控件点选筛选条件（如年龄范围 `age`、职业 `job`、婚姻状况 `marital`、教育程度 `education`、联系月份 `month`、上次营销结果 `poutcome` 等）,Then 指标卡与所有图表实时响应筛选结果并动态更新。
- AC3: Given 筛选后数据集非空,When 页面渲染可视化看板,Then 至少展示目标变量认购分布图、分类特征（如 `job`/`education`/`month`）认购转化率对比图，以及关键数值特征（如 `age`/`duration`/`cons_conf_index`）在认购与未认购群体间的分布对比图，且支持交互悬停查看具体数值。
- AC4: Given 用户选择的筛选组合导致匹配样本数为 0,When 页面重新计算统计指标与图表,Then 页面给出友好的“当前筛选条件下无匹配数据”提示，不抛出未捕获异常。

技术备注:
- 数据读取与过滤逻辑封装在 `src/data_loader.py` 纯函数/独立模块中，保证不依赖 Streamlit UI 即可进行单元测试。

---

### US-3 银行营销认购模型离线训练与质量门禁 · 状态: Backlog

作为 **算法工程师 / 开发者**,
我想要 基于 `data/train.csv` 运行可复现的离线训练脚本，产出二分类预测模型及特征元数据并通过质量门禁,
以便 为在线预测系统提供准确稳定的推理模型，并在 CI 中防止低质量模型上线。

验收标准:
- AC1: Given `data/train.csv` 存在,When 执行离线训练入口（如 `python -m src.trainer`）,Then 使用固定随机种子完成训练集/验证集划分、预处理 Pipeline（类别特征编码、数值特征处理）与分类模型训练，并将模型产物与特征选项元数据保存至 `models/` 目录。
- AC2: Given 模型训练完成,When 在保留验证集上计算评估指标,Then 验证集 `ROC-AUC >= 0.75`，同时输出 Accuracy、Precision、Recall、F1 等核心指标。
- AC3: Given 在本地或 CI 中执行门禁命令（如 `python -m src.trainer --check-auc`）,When 模型指标达标,Then 命令退出码为 0 并打印 ASCII 友好的指标摘要；若未达标则退出码非 0 阻断流水线。
- AC4: Given 训练产出的特征元数据文件,When 在线预测模块读取该元数据,Then 可获得各分类特征的可选枚举值与各数值特征的合理范围/默认值，保证训练与推理特征严格对齐。

技术备注:
- 注意 Windows 控制台编码兼容，训练日志输出避免使用非 ASCII 特殊符号，防止 GBK `UnicodeEncodeError`。
- 离线训练需兼顾构建速度与准确率（建议秒级~十秒级完成），以便 CI 与 Docker 构建阶段快速执行。

---

### US-4 点选式在线客户认购意愿预测页面 · 状态: Backlog

作为 **银行客户经理 / 业务人员**,
我想要 在 Web 应用的在线预测页面中通过点选和结构化表单输入客户与营销特征，一键预测客户是否会认购定期存款,
以便 在客户沟通前后快速评估转化概率并辅助营销决策。

验收标准:
- AC1: Given 离线模型已训练就绪,When 用户切换到「在线预测」页面,Then 页面展示结构化点选/输入控件覆盖模型所需的全部 20 个业务特征（类别特征如 `job`、`marital`、`education`、`default`、`housing`、`loan`、`contact`、`month`、`day_of_week`、`poutcome` 提供下拉选择/单选按钮；数值特征如 `age`、`duration`、`campaign`、`pdays`、`previous` 及宏观经济指标提供滑块/数值步进选择，并预置合理默认值）。
- AC2: Given 用户完成点选输入,When 用户点击「预测是否认购」按钮,Then 系统调用 `src/predictor.py` 完成推理，并在页面清晰展示预测结论（如「会认购 (yes)」或「不会认购 (no)」）以及认购概率百分比。
- AC3: Given 用户输入边界值（如最大/最小年龄、0 次联系或极端通话时长）,When 触发预测,Then 系统正确完成特征对齐与推理并返回有效结果，不发生特征列缺失或类型错误。
- AC4: Given `models/` 下尚无已训练模型文件,When 访问预测功能或调用预测接口,Then 系统给出明确可读的错误/引导提示（或按约定触发引导说明），不直接崩溃。

技术备注:
- 推理逻辑封装在 `src/predictor.py`，输入为结构化字典或数据类，输出为包含预测标签与概率的明确结构，便于 `pytest` 完整覆盖。

---

### US-5 Docker 容器化打包与 8004 端口上线验证 · 状态: Backlog

作为 **项目负责人**,
我想要 将 Streamlit 双功能应用与离线训练流程打包进 Docker 镜像并在服务器 8004 端口自动部署运行,
以便 通过公网地址直接访问服务并确认生产环境运行稳定。

验收标准:
- AC1: Given 项目根目录 `Dockerfile`,When 执行 `docker build`（支持 `PIP_INDEX_URL` 构建参数）,Then 镜像内仅安装 `requirements.txt` 生产依赖，并在构建阶段自动完成离线模型训练产物生成，构建成功且镜像可离线启动。
- AC2: Given 容器启动运行,When 外部或本机访问 `http://localhost:8004/_stcore/health`,Then 健康检查返回 HTTP 200；访问 `http://<SSH_HOST>:<PORT>` 可正常使用「数据分析」与「在线预测」两个页面。
- AC3: Given 代码合并至 `main` 触发 CD 工作流,When CD 流水线执行完毕,Then 能够幂等替换旧容器、自动处理端口占用回退（`8004~8014`），并在流水线日志中打印最终端口、健康检查结果与访问地址。

---

## 5. 非功能需求

- **安全**:密钥（`SSH_PRIVATE_KEY`、`SSH_HOST`、`SSH_USER` 等）只进 GitHub Secrets，不进 Git。
- **可维护**:一需求（或一模块）一小 PR，逻辑分层清晰（`src/` 核心逻辑与 `app.py` 界面分离），避免大爆炸式提交。
- **可测试**:核心数据处理、模型训练与预测逻辑（`src/`）必须有完备的单元测试，覆盖率 >= 80%，不依赖外部网络。
- **可部署**:生产镜像仅装运行依赖，部署脚本 `set -e` 失败即停，部署后必须通过 `/_stcore/health` 健康检查。
