# PROGRESS · BankDataAnalysis 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-12-09 · by AI)

- **阶段**:`第①步（建仓 + 配 Secrets · 等待确认门 1）`
- **上一步完成**:`已初始化本地 Git 仓库与 GitHub 远程仓库（BankDataAnalysis），完成最小引导提交至 main（含 .gitignore、占位 README.md、standards/、data/）`
- **下一步 (TODO 第一条)**:`等待用户在 GitHub 仓库配置 Secrets（SSH_PRIVATE_KEY / SSH_HOST / SSH_USER）并确认后，进入第②步切出 feature 分支`
- **阻塞项**:`确认门 1：等待用户配置 GitHub Secrets（SSH_PRIVATE_KEY / SSH_HOST / SSH_USER）`

---

## 待办清单 (TODO, 按优先级)

1. - [x] **确认门 0**: 用户已确认 `standards/00-project-context.md` 与 `standards/01-requirements.md`
2. - [ ] **第①步 · 配 Secrets（确认门 1）**: 用户在 GitHub 仓库配置 `SSH_PRIVATE_KEY`、`SSH_HOST`、`SSH_USER`，并确认已配置（AI 用 `gh secret list` 核对）
3. - [ ] **第②步 · 开 feature 分支**: 从 `main` 切出第一条功能分支（如 `feature/1-init-engineering-cicd`）并向用户确认分支名
4. - [ ] **第③步 · 模块 1（工程骨架与 CI/CD）**: 编写 `pyproject.toml`、`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`.dockerignore`、`.github/workflows/ci.yml` 与 `cd.yml`（端口 8004，健康检查 `/_stcore/health`），并逐模块汇报
5. - [ ] **第③步 · 模块 2（数据处理与分析逻辑）**: 实现 `src/data_loader.py`（数据加载、校验、多维筛选与统计分析）及 `tests/test_data_loader.py`
6. - [ ] **第③步 · 模块 3（离线训练与在线推理）**: 实现 `src/trainer.py`（离线训练、元数据导出、`--check-auc` >= 0.75 门禁）和 `src/predictor.py`（点选特征构造与预测推理）及对应单元测试
7. - [ ] **第③步 · 模块 4（Streamlit 双功能页面）**: 实现 `app.py`（数据分析交互页面 + 点选式在线认购预测页面）与交互冒烟测试
8. - [ ] **第④步 · 本地 CI 自检**: 由 AI 执行 `ruff format --check .`、`ruff check .`、`pytest --cov=src --cov-fail-under=80`、`python -m src.trainer --check-auc`，全绿后汇报
9. - [ ] **第⑤步 · 触发 PR**: 推送分支并 `gh pr create` 发起 PR，监控 GitHub Actions CI（含 `docker build`）复检全绿并汇报 PR 链接
10. - [ ] **第⑥步 · 人工审核 → 合并 → CD**: 停下等待人类 Review 与合并 PR；合并后监控 CD 自动部署到服务器 `8004` 端口并汇报 `/_stcore/health` 健康检查与访问地址

---

## 关键决策记录 (ADR)

| 日期 | 决策 | 理由 |
|---|---|---|
| 2026-12-08 | Web 框架采用 Streamlit，容器内固定端口 `8004`，健康检查使用 `/_stcore/health` | 符合用户指定技术栈与端口要求，Streamlit 原生支持数据分析交互控件、点选预测表单与内置健康检查接口 |
| 2026-12-08 | `data/` 公开教学数据集（约 3.7 MB）纳入 Git，`models/` 模型产物不进 Git | 保证 CI runner 和 Docker 构建阶段可复现读取数据并离线训练，同时避免二进制模型文件污染 Git 历史 |
| 2026-12-08 | CD 主机端口优先 `8004`，预留 `8004~8014` 自动回退区间 | 满足用户指定 `8004` 端口需求，同时遵循 `05-cicd-standards.md` 避免主机端口被占用导致部署失败 |
| 2026-12-08 | 离线模型门禁设为验证集 `ROC-AUC >= 0.75` | 确保二分类认购预测模型具备有效区分度，并在本地与 CI 阶段通过 `python -m src.trainer --check-auc` 自动卡点 |

---

## 已知坑 (GOTCHAS)

- 暂无真实运行踩坑记录（后续如遇 Conda ToS、Windows GBK 输出编码、Docker 端口冲突或 CI 路径问题将按“现象-根因-解决-验证”格式追加至此）。

---

## 里程碑 (DONE)

- [x] **2026-12-09**: 完成第①步建仓动作：初始化本地 `main` 分支最小引导提交，创建 GitHub 远程仓库并推送，停在确认门 1 等待配置 Secrets。
- [x] **2026-12-08**: 完成 `standards/` 全套规范阅读与 `data/` 数据集勘察（`train.csv` 22,500 行 / `test.csv` 7,500 行），填妥 `00-project-context.md`、`01-requirements.md` 与 `PROGRESS.md` 第一批 TODO，停下等待用户确认。

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
