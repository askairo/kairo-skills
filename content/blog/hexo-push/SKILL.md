---
name: hexo-push
description: 将 Clippings 或 Agent 加工稿发布为 Hexo 文章，按用户本机 blogRoot 写入 source/_posts 的年份目录，并执行精确 Git 提交和 Hexo 部署。用于博客发布、重新发布、去重更新、分类标签确认，以及避免把博客文件写入当前业务项目。
---

# Hexo Clipping 发布工具

本技能属于 `content/blog`（与 `content/media` 平级的站点/长文内容线），配置域仍是 `local-config/blog/`，**不要**写入 media 的 contentRoot 或平台 queue。

自动将 Clippings 目录中的最新文章转换为 Hexo 博客格式并发布。

## 职责边界

- **Agent 负责内容理解**：阅读全文，判断是否需要翻译、润色、精简，生成自然的标题、摘要、分类和 tags。
- **脚本负责机械发布**：读取 Markdown、生成 Hexo front matter、去重更新、写入文件、执行 git 和 Hexo deploy。
- 用户不需要记脚本参数。用户用自然语言确认分类、标签和发布意图；Agent 将确认结果转换为脚本内部参数。
- skill 源码仓库是长期维护源；Codex/Kimi 等用户目录里的 skill 只是同步安装目标。具体源码路径由 `skills-loop` 配置解析，不在本技能中写死。

## 路径与配置边界

- `blogRoot` 是博客领域共享配置，只能保存在 `<AGENTS_HOME>/local-config/blog/config.json`。
- 首次使用且无法自动识别 Hexo 根目录时，先询问用户，再用 `--blog-root <path> --save-config` 写入唯一配置文件。
- 不读取工作目录、Skill 目录、隐藏点文件、通用用户配置目录或环境变量中的旧配置，不提供迁移回退。
- 技能固定推导文章根目录为 `<blogRoot>/source/_posts`，Clippings 为其下的 `Clippings`。
- 新文章固定写入 `<blogRoot>/source/_posts/<yyyy>/<yyyyMMdd>.md`；`source/_posts` 只是外层目录，年份目录由脚本创建。
- 更新已有文章时保留原文件路径，不强制迁移到当前年份。
- 正式博客文件禁止写入当前业务项目。`--content-file` 仅作为只读输入，不能改变最终输出位置。
- 写入前必须校验 `<blogRoot>/_config.yml`、`<blogRoot>/source/_posts` 和 `<blogRoot>/.git`。

## 推荐交互流程

1. 解析并校验 `blogRoot`；缺少配置时询问用户并保存到用户目录。
2. 读取 `<blogRoot>/source/_posts/Clippings` 的最新文章，或使用 `--content-file` 读取 Agent 加工稿。
3. 解析 front matter 和正文。
4. 如果文章仍有英文残留、翻译腔、过长或结构松散，Agent 先生成一版发布预览稿给用户确认。
5. Agent 推荐分类和 tags，用户可以自然语言修改，例如“分类改成杂谈，tags 用第一组”。
6. 用户确认发布后，Agent 使用脚本发布，并确保最终生成文件的 `categories` 和 `tags` 与用户确认一致。
7. 发布完成后检查最终路径、Git 精确提交、push 和 `hexo deploy` 结果。

## 分类和标签规则

可用分类默认是：
- `AI`
- `工作`
- `健康`
- `杂谈`

分类和 tags 优先由 Agent 基于文章语义判断，脚本关键词分类只作为兜底。对于跨主题文章，应以文章主旨而不是个别关键词决定分类。

示例：一篇讨论日本企业制度、制造业和半导体供应链的文章，虽然出现 AI、半导体关键词，但主旨是企业制度和商业观察时，更适合 `杂谈`。

## 发布前预览

当用户要求“先预览”“先输出到对话框”“确认后再发布”时：

1. Agent 不应直接运行完整发布流程。
2. Agent 应先输出精简后的 Markdown 预览，包括标题、摘要、正文结构、分类和 tags。
3. 用户确认后，Agent 再调用脚本。
4. 若需要使用加工稿发布，将加工稿写入系统临时 Markdown 文件，通过 `--content-file` 交给脚本，不要覆盖原始 Clippings，也不要写入业务项目。

## 脚本能力（Agent 内部使用）

用户不需要直接输入这些参数；它们是 Agent 将自然语言意图落到脚本的内部接口。

```powershell
python <agent-skills-dir>\hexo-push\scripts\publish.py `
  --agent-home <agent-home> --blog-root <absolute-hexo-blog-root> --save-config `
  --category 杂谈 `
  --tags-file <tags临时文件> `
  --description-file <摘要临时文件> `
  --content-file <加工稿临时文件>
```

常用参数：

- `--description-file <path>`：传入 Agent 生成或确认过的摘要，避免 Windows 中文长参数截断。
- `--category <name>`：传入用户确认的分类。由 Agent 使用，不要求用户手写。
- `--tags <a,b,c>` / `--tags-file <path>`：传入用户确认的 tags。推荐用文件，避免转义问题。
- `--content-file <path>`：使用 Agent 生成的完整 Markdown 加工稿发布，保留原始 clipping 不变。
- `--blog-root <path>`：显式指定用户本机 Hexo 博客根目录。
- `--agent-home <path>`：从源码目录运行时显式指定当前 Agent Home；安装后可自动确定。
- `--save-config`：将校验通过的 `blogRoot` 保存到用户目录配置。
- `--dry-run`：生成并打印发布内容，不写文件、不 git、不 deploy。
- `--skip-git`：只写入文件，不提交推送。
- `--skip-deploy`：提交推送源码，但不执行 Hexo deploy。
- `--deploy-retries <n>` 指部署总尝试次数，默认 1。仅在确认部署可安全重复时显式提高。

部署时优先使用 `<blogRoot>/node_modules/.bin/hexo.cmd`（Windows）或本地 `hexo`，再回退到系统 PATH。找不到 CLI 或部署失败时必须返回失败，不能把未部署报告为成功。

## 路径解析

`blogRoot` 优先级：自然语言/`--blog-root` > 当前 Agent 的统一博客配置 > 自动推断当前 Hexo 根目录。无法确定时必须询问用户，不得猜测个人路径。

与 `dialogue-refine` 共用唯一配置文件：

```text
<AGENTS_HOME>/local-config/blog/config.json
```

示例：

```json
{
  "version": 1,
  "blogRoot": "<absolute-hexo-blog-root>"
}
```

配置由使用技能的 Agent 在获得用户输入并校验后写入当前 Agent Home，不进入 Git。旧配置位置和旧字段不读取、不迁移。

正式文章目录结构：

```text
<blogRoot>/source/_posts/
├── Clippings/
├── Dialogues/
└── <yyyy>/
    └── <yyyyMMdd>.md
```

## Hexo 文档格式

```markdown
---
title: "文章标题"
date: 2026-04-02 13:58:00
tags:
  - tag1
  - tag2
categories:
  - 杂谈
source: "原文链接"
author: "原作者"
created: "2026-04-02"
---

摘要

<!--more-->

正文
```

## 去重机制

仅将 `source/_posts/<yyyy>/<yyyyMMdd>.md` 视为发布记录。预演并核对计划更新和删除的路径，保留原始对话、剪藏与加工稿。

1. 双方都有 `source` 时按 URL 匹配，来源不同的同名文章独立保留。
2. 一方缺少来源时按标题匹配。多条候选存在不同来源或内容冲突时，先消除歧义再执行。
3. 如果找到多篇重复文章，保留最早发布的一篇，删除其他重复文章。
4. 更新文章使用 `update:` commit 前缀，新文章使用 `add:` commit 前缀。

## 发布后校验

发布完成后，Agent 应检查：

- 最终生成文件路径。
- front matter 中 `categories` 是否等于用户确认分类。
- `tags` 是否完整保留用户确认结果。
- `git commit` 和 `git push` 是否成功。
- Git 提交是否只包含本次文章及明确删除的重复文件，不能使用 `git add .` 纳入无关修改。
- 分别核对远端提交、部署结果和线上文章。能访问站点时核对标题与本次变更片段，无法验证时明确缺口。推送或部署中断先查远端状态，只恢复未完成步骤，保留加工稿。

## 注意事项

- 如果文章需要翻译、润色或精简，优先使用 `--content-file` 发布加工稿，避免改动原始 Clippings。
- 不要在业务项目中创建博客 worktree、草稿目录或正式文章；临时加工稿使用系统临时目录。
- 如果用户明确要求保留原文，则不要改写正文，只生成摘要和 Hexo front matter。
- 确保博客仓库已配置 git remote 和 Hexo deploy。
- 脚本只使用 Python 标准库，避免在不同 Agent 环境安装额外依赖。
