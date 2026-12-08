# PROGRESS · BankDataAnalysis 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-12-09 · by AI)

- **阶段**:`第⑤步（触发 PR · 等待 CI 复检与人工 Review）`
- **上一步完成**:`完成 US-1 工程骨架、最小 Streamlit 入口、Dockerfile、CI/CD 配置及单元测试，本地 CI 自检全绿（5 passed，覆盖率 100.00%）`
- **下一步 (TODO 第一条)**:`等待 GitHub Actions CI 全绿并由人工 Review 合并 PR #1；合并后进入第⑥步监控 CD 自动部署至 8004 端口`
- **阻塞项**:`无（等待确认门 3/4）`

---

## 待办清单 (TODO, 按优先级)

1. - [x] **确认门 0**: 用户已确认 `standards/00-project-context.md` 与 `standards/01-requirements.md`
2. - [x] **第①步 · 配 Secrets（确认门 1）**: 已通过 `gh secret list` 确认 `SSH_PRIVATE_KEY`、`SSH_HOST`、`SSH_USER` 已配置
3. - [x] **第②步 · 开 feature 分支**: 已从 `main` 切出 `feature/1-init-engineering-cicd`（关联 Issue #1）并获确认
4. - [x] **第③步 · 模块 1（工程骨架与 CI/CD）**: 已编写 `pyproject.toml`、`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`.dockerignore`、`.github/workflows/ci.yml` & `cd.yml`、`src/config.py`、`app.py` 与单元测试
5. - [x] **第③/④步 · 本地 CI 自检（确认门 3/4）**: `ruff format --check .`、`ruff check .`、`pytest --cov=src --cov-fail-under=80` 全部通过（5 passed，覆盖率 100.00%）并获用户确认
6. - [ ] **第⑤步 · 触发 PR（US-1）**: 推送 `feature/1-init-engineering-cicd` 并发起 PR（`closes #1`），监控 CI（含 `docker build`）复检全绿并停下等待人工 Review
7. - [ ] **第⑥步 · 人工审核 → 合并 → CD（US-1）**: 停下等待人类 Review 与合并 PR；合并后监控 CD 自动部署到 `8004` 端口并验证 `/_stcore/health`
8. - [ ] **后续迭代 · 模块 2（US-2 数据分析页）**: 切新分支实现 `src/data_loader.py` + Streamlit 数据分析交互页 + 单测
9. - [ ] **后续迭代 · 模块 3（US-3 离线训练与门禁）**: 切新分支实现 `src/trainer.py`（`--check-auc` >= 0.75）+ 单测
10. - [ ] **后续迭代 · 模块 4（US-4 点选式在线预测）**: 切新分支实现 `src/predictor.py` + Streamlit 点选式在线预测页 + 端到端测试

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

- **Windows Conda 服务条款报错（`CondaToSNonInteractiveError`）**：新建 Python 3.11 环境前需先对 `main`/`r`/`msys2` 三个渠道各执行一次 `conda tos accept --override-channels --channel ...`；已按规范执行并通过验证。
- **`AppTest.from_file("app.py")` 相对路径解析**：在 `tests/test_app_smoke.py` 中直接传 `"app.py"` 会被解析为 `tests/app.py` 导致 `FileNotFoundError`；改用 `Path(__file__).resolve().parent.parent / "app.py"` 后通过验证。

---

## 里程碑 (DONE)

- [x] **2026-12-09**: 完成 US-1（模块 1）工程骨架与 CI/CD 编写，新建本地 conda `bankdata`（Python 3.11.18）并完成本地 CI 自检（`ruff format --check .`、`ruff check .`、`pytest --cov=src --cov-fail-under=80` 全部通过：5 passed，覆盖率 100.00%）。
- [x] **2026-12-09**: 确认 Gate 1 通过（`gh secret list` 核对 3 个 SSH Secrets 就绪），创建 Issue #1 并切出 `feature/1-init-engineering-cicd` 分支。
- [x] **2026-12-09**: 完成第①步建仓动作：初始化本地 `main` 分支最小引导提交，创建 GitHub 远程仓库并推送，停在确认门 1 等待配置 Secrets。
- [x] **2026-12-08**: 完成 `standards/` 全套规范阅读与 `data/` 数据集勘察（`train.csv` 22,500 行 / `test.csv` 7,500 行），填妥 `00-project-context.md`、`01-requirements.md` 与 `PROGRESS.md` 第一批 TODO，停下等待用户确认。

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
