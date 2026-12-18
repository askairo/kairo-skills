---
name: douyin
description: 抖音平台策略与发布子技能：对已核验内容资产完成抖音平台筛选、短视频改编、受控发布与核验。Use when Codex needs to adapt, publish, or review content specifically for Douyin. Source retrieval, downloads, account data, and asset paths belong to media-core external records and local configuration. Do not use for credentials or unverified claims.
---

# Douyin

本技能处理抖音平台筛选、改编、发布和核验。`media-loop` 可以在供给不足时提出生产请求，`media-core` 负责来源发现、下载、资源验收、版权、去重、游标和 ready 资产，`media-ops` 负责重新扫描并传入已验收资产、目标账号和本机策略。本技能不获取来源、不下载第三方媒体、不维护账号、来源组、资源路径或游标，也不把生产请求直接视为可上传资产。

## Assess platform fit

- 根据资产的媒体形态、事实边界、编辑主线和目标账号的本机策略，判断是否适合音乐现场、知识口播、生活方式或其他短视频表达；不以全站热度替代适配度。
- 记录前三秒清晰度、完播潜力、画面/字幕可执行性、信息密度、互动入口和可加入的原创解释；来源、授权、去重和资源可用性以已核验资产为前提。

## Select and score candidates

- 先过硬门禁：核心事实可回溯、来源和日期明确、音频/画面可合法使用、没有未处理的隐私或高风险主张；任一失败都不进入脚本。
- 在 `media-ops` 通用分之外保留抖音专属判断：前三秒清晰度、完播潜力、画面/字幕可执行性、信息密度、评论话题和系列延展性。
- 绝对播放量、点赞量和热搜位置只作规模信号。优先选择能让陌生用户快速理解、看完有收获、愿意评论或收藏的主题；不要把“更高播放”写成“更适合账号”。
- 同一事件的转载、剪辑和评论聚为一个候选，优先引用最早或最权威来源；记录淘汰理由，不能为了凑数量降低事实或版权标准。

## Adapt into a short video

- 默认交付一份可拍摄脚本：标题/封面文案、时长目标、前三秒钩子、分镜、口播、屏幕字幕、画面素材、来源卡和结尾互动。
- 标题先读取账号平台风格中的模板；没有账号模板时，音乐现场默认使用“可搜索信息 + 可感知现场”的结构，不把所有作品写成同一个流量标题。
- 音乐现场标题通常按“艺人 live《歌名》｜现场亮点/情绪钩子｜活动名称 城市/站点 年份”组织；如果没有可核实的现场亮点，退回“艺人 live《歌名》｜现场版｜活动名称 城市/站点 年份”。
- 音乐系列文案先服务听众辨认歌曲、认识演唱者和进入演绎。生成/重写音乐文案或排查模板生硬时，读取 [music-copy.md](references/music-copy.md)；不强制情绪钩子、画面细节或每条互动。
- 生成标题和正文前读取目标账号最近至少 5 条已发布/已提交成稿；比较开场句、信息顺序、核心谓语、署名句和标签组合。连续两条不得复用同一正文骨架，最近 5 条中不得出现仅替换歌名的模板化文案；同时比较当前队列的先序文案。信息不足时使用自然简短的作者/曲名介绍，不为避重硬凑物件、情绪或背景故事。
- 不根据源标题、文件名或标签中的 `original` / `原创` 自动宣称作品原创。只有 canonical asset 的 `factBoundary` 含独立核验的作者或词曲归属证据时，才可使用“原创歌曲”“原作者”“词曲作者”等表述；证据不足时使用“演唱《歌名》”“这首《歌名》”或“Frank 的一段吉他演唱”等中性表达，且标签不得使用 `#原创音乐`。
- “现场版”和“音乐实录”不必同时出现；标签通常按“艺人 → 歌名 → 活动/现场特征”排列，控制数量并避免重复标题正文。
- 现场亮点必须真实出现在视频中，例如全场合唱、雨中演出、观众互动、乐手独奏或明显的情绪变化；不得为了提高点击虚构氛围。
- 知识/科技口播优先采用“具体变化 → 证据 → 为什么重要 → 对普通人的影响 → 一个问题或动作”；每条视频只解决一个问题。
- 每个镜头写清画面、口播、字幕和来源。数字、专有名词、限定条件和“不确定”应直接上屏，避免只靠配音传递关键事实。
- 钩子必须具体且与正文兑现，不用“惊天内幕”“赶紧转发”等虚假紧迫感；不能把预测、营销话术或个人推断写成已发生事实。
- 口播先写可自然朗读的短句，再压缩字幕信息；字幕不得遮挡主体，画面变化要服务理解，不用无关素材填充时长。
- 结尾只设置一个具体互动入口，例如“你更在意速度还是成本？”或“要不要做下一集实测？”；系列内容要说明下一集解决什么问题。

## Produce and review

剪辑或转码后按正常速度连续预览最终文件的开头、关键动作或转场、结尾，核对声画同步、字幕时机、卡顿和截断。记录异常时间点，修正后复查同一段。静帧与轨道信息只能证明部分属性，无法播放或听音时如实保留验证缺口。

- 发布前检查：视频比例和时长、前三秒是否独立成立、口播是否能在目标时长内完成、字幕是否可读、关键事实是否有来源卡、音乐/画面/肖像是否有权限、账号身份是否正确。
- 只接受 `media-core` 已验收、可追溯的媒体资产进入上传；上传前确认文件可播放、时长与资产记录一致、视频轨存在；音乐视频还必须确认音频轨存在且预览能听到声音。只看到“下载完成”或“上传成功”不能替代音视频验收。
- 供给恢复后必须重新读取 canonical asset 与 distribution target：只有 `lifecycleState: ready`、目标未完成且账号、事实、版权、媒体与幂等门禁通过时才进入上传；`plannedAt` / `preferredWindow` 只作排序与审计，不阻断已触发的运行。`productionRequest`、候选记录、下载完成事件或资源目录中孤立文件都不是上传依据。
- 若上传后的预览无声、时长异常、黑屏或画面与候选不符，立即停止发布；重新取得媒体后，通过“替换视频”重新上传，并等待新的上传成功状态和预览刷新后再次验收。不得用静音版本试发。
- 首次上传、上传异常或用户已上传后的续接，先读取 [同一 Tab 上传与预览恢复](references/upload-recovery.md)，按当前配置通道选用同一 Tab 的文件选择器。分别记录文件选择回执与平台预览验收，复用已有的正确预览。
- 来源 URL、授权范围、下载记录和作者署名由内容资产及其来源协议保留。公开字段如何呈现署名、来源或商业披露，由目标账号的本机策略决定；不得暗示与作者或原平台官方存在未获确认的合作关系。
- 对商业合作、产品体验、股票或高影响主题，补齐必要披露，并把事实、推断和建议分开；不提供投资、医疗或法律结论。
- 发布后记录播放、完播/平均观看、互动、收藏、分享、关注转化和负向反馈，并按内容支柱、时长、首句、媒体形态和互动入口复盘。单条爆款不能单独证明某种模板稳定有效。

## Publish

- 使用 `chrome-mcp` 且运行时通过 Unified Computer Use 暴露 `family: chrome`、`type: extension` browser 时，先用 `cua.getState()` 找到该 browser，再用 `cua.getTab(...)` 接管抖音创作者中心 Tab。旧版工具名缺失时，以当前 Chrome extension browser 和抖音 Tab 是否可见为准。
- 使用 `playwright-mcp` 时，按 `media-ops` 的 Profile 路由恢复已授权的创作者中心 Tab，并实读账号。若需用户在授权页点 **Allow & select**，保留发起请求的 MCP 连接。授权后的标签核对、上传、发布及结果核验都沿用该连接和原 Tab。
- 通过受控登录会话发布时，先核对当前抖音账号与配置中的公开身份一致，再创建草稿。
- 若 `media-ops` 传入 `browserProfileRef`，先确认当前 Chrome Profile 已完成路由；Profile 路由缺失、切换失败或抖音公开身份不一致时停止，不创建草稿。
- 使用已声明的 `chrome-mcp` 或 `playwright-mcp` 操作 Chrome 时，进入抖音发布页、作品管理页和发布结果核验前，先通过该通道重新读取当前 Tab 的 DOM/可访问页面状态；不得依赖桌面布局、窗口坐标或旧快照判断控件存在。
- 作品管理页的核验必须显式确认“全部作品”/作品标签组、作品总数或搜索作品控件可见。若这些控件缺失、被折叠到溢出菜单、只显示导航壳或页面布局异常，先等待页面重排并重新读取当前浏览器 MCP state，再定位控件；不要直接把旧作品列表或导航壳当作刷新结果。
- 发布后核验优先在当前浏览器 MCP 读取的作品管理页使用可见的“全部作品”或“搜索作品”控件检索本条标题，再同时匹配标题、正文和时长；最多进行配置允许的刷新次数。没有看到“全部作品”按钮不构成发布失败证据，也不允许因此随机导航或再次点击发布。
- 若内容管理可读但 `creator-micro/content/upload` 持续空白，按页面运行时故障处理。保留用户已打开或指定保留的创作者 Tab。确认当前没有待核验的上传、编辑或发布副作用后，优先在同一 Tab 重新读取状态并从创作者入口恢复一次。需要换页时，只关闭本轮创建、失效且可安全清理的临时 Tab。若 Chrome 明确显示“网站无法正常运行”且建议允许第三方 Cookie，可在已授权的当前 Profile 中仅为 `creator.douyin.com` 打开站点级第三方 Cookie、让页面自动重载，再重新核对账号和上传控件。超出恢复预算时保留 ready 目标、媒体和游标，记录具体运行时阻塞。
- 创建草稿前完成近期文案去重并在运行记录中保存 `recentCopyRefs`、本条采用的表达角度和被避开的重复骨架。若不能读取近期至少 5 条成稿，或无法确认本条不是仅替换歌名的重复文案，停止自动发布并记录 `recent_copy_window_unverifiable`。
- 读取 `media-ops` 当前账号 `styleRef` 对应的 `copyContract`，先生成机器可校验的 `copyPlan`：`title`、`caption`、`selectedAngle`、`recentCopyRefs`、`avoidedPatterns`。合同缺失或字段不完整时记录 `copy_contract_missing` 并停止，不自行发明另一套格式。
- 对 Frank 系列按账号当前 copyContract 版本校验；v2 标题保留艺人/曲名且不超30字，演绎角度可选，优先完整曲名；正文清楚保留演唱者和曲名，不要求固定句序、中性动词或额外画面/声音事实。可选事实必须有证据；若配置仍要求 supportedFact 等旧硬门禁，先按用户已授权的配置变更同步版本，不静默绕过。
- 创建草稿后重新读取标题、完整文案、媒体预览/时长/声音、可见范围、定位/话题和发布按钮状态；以这次读取结果为准，不凭记忆恢复用户删除的文案行或标签。若编辑器会追加而不是替换文本，标题可用 set_value；富文本正文不得对非空字段直接 set_value。
- 富文本简介必须使用低自由度编辑协议：通过当前已声明浏览器 MCP 获取新页面 state → 聚焦正文 → 全选清空 → 重新读取确认正文为空且计数为 0 → 通过同一通道一次性写入纯文本 → 同时复读正文、计数和预览。若自动生成的旧文案重新出现、正文追加、截断、输入法残留或可访问值与预览不一致，立即停止最终发布；丢弃未提交草稿或重建，不用连续局部替换修补错误文本。
- 最终发布前必须把页面实读值与 `copyPlan` 逐字段比较；缺少当前合同要求的作者、歌名、近期引用或避重记录，或出现无证据的声音/背景主张时，不得点击发布。
- 抖音发布默认关闭“允许下载”（等价于选择“不允许下载”）。在点击最终发布按钮前，必须重新读取该开关的实际状态；如果仍处于允许下载、控件状态不明，或页面没有可确认的不允许下载状态，立即停止并不得点击发布。无人值守运行也不得跳过这项门禁。
- 抖音公开字段发布前检查 `http://`、`https://`、`www.` 和原始来源 URL；除非用户或配置明确允许，否则标题、正文、话题和置顶评论都不得携带外部链接。来源链接只留在证据卡、审计记录和顺序状态中。
- 发布前确认最终发布按钮的精确可访问名称、可见实例数为 1 且处于可用状态；若按钮数量不唯一或状态不明则停止。最终发布按钮只点击一次。点击后不要因页面跳转、按钮消失或短暂无提示而再次点击。
- 发布后等待页面完成跳转和异步刷新，再按证据强度核验：优先在作品时间线或管理页搜索并同时匹配本候选的“标题 + 正文 + 时长”；其次看作品总数是否增加且该新条目状态为“已发布”或“审核中”，最后才使用 toast/作品 URL 作为辅助证据。若跳到与本候选无关的历史作品详情，视为 `publish_unconfirmed`，不是成功证据；最多做配置允许的两次刷新/只读核验，不得继续随机导航或再次点击发布。
- 若作品时间线尚未刷新，先等待并重新读取页面；若仍无明确成功、审核中或错误状态，报告“已提交但结果待确认”，保留结果页，不盲目重试。只有明确失败且页面仍处于可编辑草稿状态时，才允许回到草稿修复后重新发布。
- 只有明确看到发布成功/审核中并能将其与本候选关联时，才把候选 ID、平台状态和时间回传给 `media-ops` / `media-core`；顺序游标及 `nextVideoId` 只由 `media-core` 按来源协议推进。结果不确定时保留状态为待确认，不推进、不删除唯一副本。
- 交互式运行在最终发布前必须展示完整成稿并等待针对该账号和该内容的明确确认；已被有效无人值守调度调用的 `scheduled_run` 按 `media-ops` 门禁执行，不重复要求逐条确认。
- 将发布结果交给 `media-ops` 完成外部文档回写；回写成功后由 `media-ops` 统一关闭本次运行创建的编辑器和结果页。结果不明确或草稿待修复时，保留必要页面，不得先关页。

### Keep scheduled runs fast without weakening gates

- Resume the same `contentId + targetId` at its earliest incomplete stage. If the target already has a verified canonical asset or a user-uploaded editor preview, reuse its recorded source/media evidence; do not rediscover, redownload, re-upload, or repeat media probes unless the file identity changed or a prior check is missing.
- Bind the existing Chrome extension browser and creator Tab once per run, then reuse that binding. Read a fresh page state after navigation or a state-changing action; do not repeat full inventory or reread unchanged fields. Before any publish action, confirm the live Tab is still the editor, not a manager page or stale accessibility view. If it is already the manager, correlate the new row read-only and never submit again.
- Treat the configured download observation duration as a ceiling, not a mandatory idle delay after a definitive error. After registering the visible download event, if it reports a terminal failure/rejection and two Downloads snapshots 10 seconds apart show no matching file or `.crdownload`, proceed to the authorized visible fallback without spending the remaining wait budget. A missing event, timeout, or lack of progress alone is ambiguous; keep bounded observations (at most 60 seconds per wait and within the source protocol's total ceiling) until the result is clear. Never overlap normal and fallback downloads while the first remains active.
- Resolve title length before asking for approval or entering the draft: count against both the configured contract and the live field cap, then present only a title the field can actually retain. If no title satisfies both, identify the smallest one-run exception once; never seek approval for a title already known to be truncated by the platform.
- Record stage start/end times and explicit wait reasons in the run checkpoint. Separate platform waits, download observation, and user-response time so the next review can target the measured bottleneck instead of attributing all elapsed time to the publishing steps.
- Once the current manager page uniquely matches title, full caption, and duration and reports `已发布` or `审核中`, settle and write back immediately. Do not repeat searches, refreshes, or setup checks after the correlation is complete.

## Clean archived Downloads sources

- 每次完成已发布目标的结果核验和本地回写后，自动检查 `~/Downloads`（含子目录）中与抖音来源视频对应的文件；不需要逐文件询问用户。
- 只清理能够明确匹配已完成分发目标且已归档 canonical 媒体的下载副本：canonical 文件必须存在、可读，且 SHA-256 与待清理文件完全一致。目标状态须为 `published` 或 `published_pending_review`，相关 registry/队列/发布账本及顺序状态已成功写回，运行锁已释放。
- 对已发布的归档目标执行一次补扫，清理下载目录中此前遗留、且 SHA-256 与这些目标 canonical 资产完全一致的重复视频。仅处理视频文件；不移动与已完成目标无关的媒体。
- 将确认的副本移入系统废纸篓（使用不会覆盖同名文件的名称），保留 canonical 归档。不得永久删除唯一副本，也不得清理处于 `ready`、草稿待修复、`publish_unconfirmed`、`uncertain`、失败或没有 canonical 匹配的文件；不处理 `.crdownload`、普通个人媒体目录中的无关视频或身份不明的文件。
- 移动后验证原 Downloads 路径已不存在、废纸篓副本哈希正确、canonical 文件仍完整；在运行记录写入清理数量、字节数及文件到归档的匹配关系。无法验证时保留文件并记录 `cleanup_pending` 和恢复条件，不改变已核验的发布结果。
