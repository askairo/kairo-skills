---
name: skills-loop
description: 管理自有技能的创建、优化、发布、回装、修复及本机配置，安装或更新第三方技能。适用于技能本身的维护，普通业务任务按对应技能执行。
---

# Skills Loop

自有技能在本地源码仓库开发，经 GitHub 分发到 `~/.agents/skills/`。支持标准位置的 Agent 直接发现，其他客户端可用适配链接，避免私有副本。根据请求选择操作，单纯拉取、检查或配置不触发发布。

## 定位与范围

- 使用本技能的 `scripts/sync.py`，下文命令相对技能目录。脚本按 `SKILL.md` 的 `name` 递归发现分组技能，也支持 `--path <package>/<skill>`。
- 优先采用用户本次参数，再查本机配置、安装目录 `.skill-source.json` 和可发现的源码仓库，环境变量仅作兜底。任意工作区均可显式传 `--local-repo <absolute-local-skills-repo>`。核对仓库、分支、来源和未提交工作，避免把业务仓库当成技能源码。
- 自有技能修改前核对上游版本，保留本地改动。第三方技能按指定来源安装或更新，只向用户维护且有权推送的仓库发布。

## 修改与验证

修改触发描述、工作流、脚本或资源时，先按 `skill-creator` 的编写规范确定内容边界。保留会改变判断的约束，按需引用细节。用真实请求说明预期结果、不能改变的行为和检查方法。

- 在源码仓库修改。用 `skill-creator` 的 `scripts/quick_validate.py <skill-directory>` 检查结构，检查差异、引用和脚本语法。用代表性输入验证实际产物，涉及覆盖或外部操作时用隔离目录或安全演练验证重跑和失败行为。
- `python scripts/sync.py publish-and-update --skill <name> --dry-run` 检查本地配置模型和 Python 语法，预览操作。实际发布执行 `py_compile`。预演不证明远端或安装目录已更新。
- 发布前核对暂存区、目标技能、`.gitignore` 和待推送提交。脚本会提交已暂存内容并暂存 `.gitignore`，有无关改动时隔离处理。仅提交本次范围。

## 分发与恢复

常规自有技能迭代使用 `python scripts/sync.py publish-and-update --skill <name> --message "<change>"` 提交、推送并从 GitHub 回装。只发布时用 `publish`。多个技能同批交付可逐个校验后精确提交并推送一次，再逐个回装。

| 请求 | `python scripts/sync.py` 后接参数 |
| --- | --- |
| 查看已安装来源 | `list` |
| 安装或指定来源 | `install --repo <owner>/<repo> --path <package>/<skill> --ref <ref>`，也可按 `--skill <name>` 选择 |
| 按已安装来源更新 | `update --skill <name>`，明确要求全部时用 `update-all` |
| 清理备份 | `cleanup-backups --skill <name> --dry-run`，核对删除范围并获授权后再实际清理，省略 `--skill` 涵盖全部 |

核对目标远端提交、安装来源和实际文件内容，比较时排除 `.skill-source.json` 与缓存。安装覆盖前的备份位于 `~/.agents/skill-backups/<name>/`。推送结果不明先查询远端，已推送但回装失败时只恢复安装和验证。报告已完成的阶段、差异和恢复位置，提醒新开会话加载更新的技能元信息。

## 本机配置约定

`<AGENTS_HOME>` 固定为 `~/.agents`。自有技能的机器配置只读写 `~/.agents/local-config/<skill-or-domain>/<skill-defined-file>`。默认以技能名为作用域，明确共享的技能可用领域名。隔离运行可显式传 `--agent-dir`、`--config-dir`，不改变默认位置。

- 技能源声明文件名、结构、允许值、默认行为、路径拼接与不可关闭的安全检查。用户配置仅保存实际根路径、账号引用、风格、来源、环境映射或策略选择。凭证和登录态使用连接器、系统凭证库或受控会话。
- 源码、示例和脚本默认值均用占位符，避免个人路径、仓库和真实账号。本机配置留在源码与安装目录之外。拒绝旧目录、点文件、多位置回退和旧文件名，不做双读或隐式迁移。发布校验失败时修正源码再验证。

本技能配置为 `~/.agents/local-config/skills-loop/config.json`，可用 `write-config --repo <owner>/<repo> --local-repo <absolute-local-skills-repo> --ref main` 生成。示例中的运行目录指向共享目录。

```json
{
  "defaultRepo": "<owner>/<repo>",
  "defaultRef": "main",
  "localRepoPath": "<absolute-local-skills-repo>",
  "agentSkillsDir": "<absolute-agent-skills-dir>"
}
```
