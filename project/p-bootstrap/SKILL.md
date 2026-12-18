---
name: p-bootstrap
description: Initialize a project workspace, GitHub repository or external kickoff documents. Use for project setup and repository naming before planning or implementation.
---

# P Bootstrap

交付用户指定的启动成果。只要文档时可直接生成，建仓、改名、克隆按本次范围执行。已有项目先核对身份与现状，保留已有工作。

## 仓库与工作区

- 以用户指定名称为准，新名称可用小写 kebab-case。确认仓库归属与可见性，复用匹配的仓库和本地目录。改名后同步对应的 `origin`。
- 从远端核对名称、可见性、默认分支和本地 `origin`。空仓库尚无提交时注明。远端操作结果不明时先查现状，避免重复创建。

## 启动文档

本次指定的文档集合根目录优先，否则读 `~/.agents/local-config/p-bootstrap/paths.yaml`。缺失时询问集合根目录，确认作为默认值后保存。配置与规划都留在代码仓库外。

```yaml
version: 1
docs:
  root: <absolute-project-docs-root>
```

在 `<docs.root>/<project-name>/` 按 [总览](references/00-overview.template.md) 和 [路线图](references/10-roadmap.template.md) 创建缺失文件。可从技能目录执行以下脚本，按需传 `-Owner`、`-DocsRoot`，只有保存默认目录时加 `-SaveConfig`。

```powershell
pwsh -File scripts/init_project_docs.ps1 -ProjectName '<project-name>' -Objective '<user-outcome>' -RepoUrl '<repo-url>' -LocalRepoPath '<absolute-local-repo-path>'
```

脚本仅搭建骨架。回读两份文档，按已知事实补齐目标用户、范围、约束及首个里程碑的场景、预期行为和检查方法。未知项明确标为待确认，避免把示例或模板当成决策。已有内容与本次目标冲突时保留原文并指出差异。

交付时给出实际路径、已核对的结果及缺口。需要后续规划时将项目文档目录交给 `p-loop`，启动本身不授权实施。
