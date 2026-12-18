---
name: dialogue-refine
description: 将 AI 对话提炼、脱敏并重构为可交给 hexo-push 的 Hexo 博客加工稿。适用于对话转文章、生产问题复盘和发布前整理。
---

# 对话提炼

交付一篇脱离原始对话仍能读懂的文章。保留问题、关键证据、判断如何变化及结论的适用范围。仅提炼时交付稿件，正式发布由 `hexo-push` 按用户授权执行。

## 素材与配置

- 优先使用指定对话或 `.md`、`.txt` 文件。按目录查找时用指定目录，否则依次查 `<blogRoot>/source/_posts/Dialogues`、`Clippings`。选最新素材前核对主题，避免误用另一段对话。
- `blogRoot` 优先使用本次指定值，否则读与 `hexo-push` 共享的 `~/.agents/local-config/blog/config.json`，最后尝试当前 Hexo 根目录。配置格式为 `{"version":1,"blogRoot":"<absolute-hexo-blog-root>"}`。仅在需要定位博客且无法确定时询问，确认后用 `--blog-root` 配合 `--save-config` 保存。隔离测试可传 `--agent-home`。
- 不把原始对话或加工稿写入业务仓库、媒体队列或资源库。默认使用系统临时目录，显式 `--output-dir` 仅限临时目录或博客的 `source/_posts`。发布核验后清理本次不再需要的临时文件，保留原始素材。

## 编辑和交付

1. 根据目标读者和用途聚焦一个问题，合并重复问答，保留影响结论的反例和后续纠正。区分已验证事实、推测与建议，外部材料标注来源。
2. 用通用角色、符号参数和最小示例替换项目、模块、类、任务、地址、账号及生产参数。未经明确授权不用业务代码。检查标题、摘要、标签、链接、代码块和图片中的泄漏，不保留密钥。
3. 可直接生成 UTF-8 Markdown，或将已脱敏的纯正文交给下方脚本封装。`--body-file` 只接收编辑后的正文，原始对话只用于解析元数据。分类从 `AI`、`工作`、`健康`、`杂谈` 选择。显式指定已审阅的标题、分类和标签，避免继承敏感元数据。

```bash
python3 scripts/refine.py <dialogue-file> --body-file <edited-body> --title '<title>' --summary '<summary>' --category '<category>' --tags '<tag1>,<tag2>'
```

4. 回读实际稿件，核对 front matter 的 `title`、`date`、`tags`、`categories`，摘要与正文之间只有一个 `<!--more-->`。核对关键结论与原始证据，排除占位文案、原始聊天残留和敏感内容。需要预览时先交付预览，有发布授权时用 `hexo-push --content-file` 指向核验过的同一稿件。
