# Lean Research Template

Anchen-AI4Math 的 Lean 研究工程起点：从命题、证明搜索到独立审计、复现和外部认证。**这是模板，不是已验证的研究成果。** 初始小定理仅用于验证工作流。

## 快速开始

1. 使用 GitHub 的 **Use this template** 创建私有研究仓库；若尚未启用模板属性，也可以 clone 后初始化自己的项目。
2. 先确定数学命题，改写 `Challenge.lean`；更新 `AnchenResearch/Results.lean`、`Audit.lean`、`ConsumerSmoke.lean`、`comparator.json` 和 `formalization.yaml`。详细证明放入 `AnchenResearch/`。
3. 让 Agent 阅读 `AGENTS.md` 和 `research/BOARD.md`，在工作分支推进，提交 PR，不直接合并主分支。
4. Linux/WSL2 下安装 elan、Python 3.11+、Git、bubblewrap，运行：

```bash
python3 scripts/check.py
bash scripts/verify.sh
```

Windows 可直接用 VS Code 和 `lake exe cache get`、`lake build AnchenResearch` 编写和构建证明；Comparator 推荐 Linux/WSL2。

## 工程标准

| 项目 | 默认设置 |
|---|---|
| Lean | `lean-toolchain` 固定的稳定版 |
| Mathlib | `lakefile.toml` 精确 commit；`lake-manifest.json` 锁定传递依赖 |
| Challenge | 独立命题，仅依赖 Mathlib，有意保留 sorry |
| Results | 命名空间内的同名同类型证明，绝不导入 Challenge |
| Comparator | 三个标准公理，工具链内置独立内核 |
| 源码规模 | 建议每文件不超过 2,000 行，硬上限 10,000；Challenge 不超过 1,000 |
| CI | 增量缓存、公开 API 测试、公理审计、根模块重放、Comparator 和日志 |
| 发布 | 人工发布 GitHub Release 后自动冷构建、验证并上传预编译归档；拒绝模板占位符 |

静态扫描不能替代内核验证。Challenge 的 intentional sorry 不得进入 Solution 的依赖链。

## 文件结构

- `Challenge.lean` / `AnchenResearch/Results.lean` / `Audit.lean`：独立命题、正式证明和公理审计入口。
- `AnchenResearch.lean`：稳定公开 API；`ConsumerSmoke.lean`：仅使用公开 API 的测试；`Solution.lean`：旧命令兼容入口。
- `AnchenResearch/`：引理、证明与证书模块。
- `comparator.json`：独立核验配置。
- `formalization.yaml`：Palomar v0.4 研究元数据，真实研究完成后补全。
- `scripts/`：源码检查、构建与验证。
- `research/`：DAG 看板、来源记录与复现说明。
- `AGENTS.md`：Codex / Claude / Gemini 等 Agent 共用规范。

## 发布与认证

冻结验证通过的 commit，运行 `python3 scripts/check.py --release`（仅用于发现占位符），按复现指南独立冷构建，记录真实日志。工具链迁移和证明压缩放在独立分支。

- [Palomar 提交规范](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md) / [提交入口](https://submit.palomar-registry.org/)
- [Leaps in Bounds 证书和外部认证](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/README.md)
- [Lean Releases](https://github.com/leanprover/lean4/releases) / [Mathlib Releases](https://github.com/leanprover-community/mathlib4/releases)；实际版本以仓库锁定文件为准。

本模板参考 [PalomarTemplate](https://github.com/PalomarRegistry/PalomarTemplate) 的 Challenge/Solution 与验证设计，默认 Apache-2.0。新项目按实际授权调整许可证与元数据。不预设研究署名，不虚构第三方认证，不自动公开研究项目。首次实际 CI 是构建验收关口。

## 跨项目复用及自动发布

先在新仓库中为包名和命名空间选择唯一名称。参见 [跨项目依赖、预编译缓存与验证](research/REUSE.md)。

```lean
module
import AnchenResearch

example (n : ℕ) : n + n = 2 * n :=
  AnchenResearch.main_result n
```

日常 `lake build` 增量编译；`bash scripts/verify.sh --cold` 清理项目构建并独立重放（保留官方 Mathlib 依赖缓存）。正式研究完成后由维护者发布 GitHub Release，工作流自动构建 Linux x86_64 预编译归档、验证并上传校验和；不会自动创建 Release 或覆盖现有资产。模板示例不能通过正式发布元数据门槛。其他平台缺少匹配的归档时回退到源码构建。

## 自动检查 Lean 稳定版

模板仓库每周一北京时间 10:17 检查 Lean 与 Mathlib 最新兼容稳定版。只有发现更新才冷构建、审计及独立验证，全部通过后创建升级 PR；不自动合并、不更新其他研究仓库。支持 Actions → Update stable Lean toolchain → Run workflow 手动触发，勾选 check_only 可仅检测。详见 [升级策略与权限](research/TOOLCHAIN.md)。
