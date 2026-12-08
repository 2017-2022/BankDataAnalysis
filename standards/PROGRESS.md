# PROGRESS · BankDataAnalysis 〔本项目活记忆 · 状态机〕

> **作用**:这是项目的“存档点”。任意 AI、任意重启会话,读它即可知道当前做到哪、下一步做什么、踩过什么坑。
> **更新时机**:每完成一个有意义步骤、每次会话结束前。
> **格式要求**:时间倒序,最新在上;短、准、可接力。

---

## 当前状态 (最后更新: 2026-12-09 · by AI)

- **阶段**:`第④/⑤步（修复 CD 部署目录权限 · 本地自检与发起 PR）`
- **上一步完成**:`已定位 CD 失败根因（非 root 用户对 /opt 无写权限），创建 Issue #3 并切出 fix/3-cd-deploy-dir，将 cd.yml 部署目录改至 $HOME/bank-data-analysis`
- **下一步 (TODO 第一条)**:`本地自检后推送 fix/3-cd-deploy-dir 并发起 PR（closes #3），待 CI 全绿并人工合并后验证 CD 上线 8004 端口`
- **阻塞项**:`无（待 PR 审核合并后再次触发 CD 验证）`

---

## 待办清单 (TODO, 按优先级)

1. - [x] **确认门 0**: 用户已确认 `standards/00-project-context.md` 与 `standards/01-requirements.md`
2. - [x] **第①步 · 配 Secrets（确认门 1）**: 已通过 `gh secret list` 确认 `SSH_PRIVATE_KEY`、`SSH_HOST`、`SSH_USER` 已配置
3. - [x] **第②步 · 开 feature 分支**: 已从 `main` 切出 `feature/1-init-engineering-cicd`（关联 Issue #1）并获确认
4. - [x] **第③步 · 模块 1（工程骨架与 CI/CD）**: 已编写 `pyproject.toml`、`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`.dockerignore`、`.github/workflows/ci.yml` & `cd.yml`、`src/config.py`、`app.py` 与单元测试
5. - [x] **第③/④步 · 本地 CI 自检（确认门 3/4）**: `ruff format --check .`、`ruff check .`、`pytest --cov=src --cov-fail-under=80` 全部通过（5 passed，覆盖率 100.00%）并获用户确认
6. - [x] **第⑤步 · 触发 PR（US-1）**: PR #2 已触发 CI 全绿并经人工合并到 `main`（`2127f39`），自动关闭 Issue #1
7. - [ ] **第⑥步 · CD 上线与修复（Issue #3）**: 首次 CD（`48107692652`）因 `/opt` 无写权限失败；在 `fix/3-cd-deploy-dir` 改用 `$HOME/bank-data-analysis` 后重走 PR 流程并验证 `8004` 健康检查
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

- **CD 非 root 用户写 `/opt` 报 `Permission denied`**：CD（`48107692652`）在 `mkdir -p /opt/bank-data-analysis` 失败；解决：将 `.github/workflows/cd.yml` 部署目录改为远程用户可写的 `$HOME/bank-data-analysis`（单引号包裹由远端展开）；待修复 PR 合并后验证。
- **Windows Git 推送 HTTPS 连接重置 / TLS 异常**：直连 `github.com:443` 超时且默认 OpenSSL 经本地代理报 `SSL_ERROR_SYSCALL`；解决：推送/拉取时使用 `git -c http.proxy=http://127.0.0.1:7890 -c https.proxy=http://127.0.0.1:7890 -c http.sslBackend=schannel ...`，拉取 Actions 日志使用 `socks5h://127.0.0.1:7890`；已验证可用。
- **Windows Conda 服务条款报错（`CondaToSNonInteractiveError`）**：新建 Python 3.11 环境前需先对 `main`/`r`/`msys2` 三个渠道各执行一次 `conda tos accept --override-channels --channel ...`；已按规范执行并通过验证。
- **`AppTest.from_file("app.py")` 相对路径解析**：在 `tests/test_app_smoke.py` 中直接传 `"app.py"` 会被解析为 `tests/app.py` 导致 `FileNotFoundError`；改用 `Path(__file__).resolve().parent.parent / "app.py"` 后通过验证。

---

## 里程碑 (DONE)

- [x] **2026-12-09**: PR #2 CI 全绿并通过人工合并至 `main`（Issue #1 关闭）；定位首次 CD 失败根因（`/opt` 权限不足），建立 Issue #3 与 `fix/3-cd-deploy-dir` 修复。
- [x] **2026-12-09**: 确认 Gate 1 通过（`gh secret list` 核对 3 个 SSH Secrets 就绪），创建 Issue #1 并切出 `feature/1-init-engineering-cicd` 分支。
- [x] **2026-12-09**: 完成第①步建仓动作：初始化本地 `main` 分支最小引导提交，创建 GitHub 远程仓库并推送，停在确认门 1 等待配置 Secrets。
- [x] **2026-12-08**: 完成 `standards/` 全套规范阅读与 `data/` 数据集勘察（`train.csv` 22,500 行 / `test.csv` 7,500 行），填妥 `00-project-context.md`、`01-requirements.md` 与 `PROGRESS.md` 第一批 TODO，停下等待用户确认。

> 反臃肿:里程碑超过 15 条时,把更早内容合并成一行摘要,保持本文件可快速阅读。
