<p align="center">
  <img src="assets/banner.svg" alt="Muse 主动学习" width="100%">
</p>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="#-安装">安装</a> ·
  <a href="#-它是怎么工作的">工作方式</a> ·
  <a href="methods/方法库.md">方法库</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Muse-skill-8b5cf6.svg" alt="Muse Skill">
  <img src="https://img.shields.io/badge/中文-English-ec4899.svg" alt="中文 / English">
</p>

---

## 这是什么

**一句话：给 Muse 装的技能包。装上之后，你的 Muse 会自己学习新本事，还能直接用我们已经学好的 18 个技能、64 条视频提示词、6 个工作流模板。**

不用懂代码，不用电脑。把下面安装那句话发给你的 Muse，它自己装好。装完这样用（直接照着说）：

| 你说 | Muse 做 |
| --- | --- |
| 「帮我做个雪原列车的视频」 | 按六段式提示词工作流生成，抽帧自检 |
| 「调研一下最近 30 天大家怎么看 X」 | 跨平台搜真实讨论，按互动评分出简报 |
| 「蒸馏一个芒格给我」 | 提炼他的心智模型，做成顾问技能 |
| 「帮我找美国的灯具进口商写开发信」 | 背调后按阶段写开发信，你确认才发 |
| 「给我建一个音乐坞空间」 | 手机上搜歌听歌的空间，现场生成 |
| 遇到它不会的事 | 自己去官方文档/GitHub 学，学会沉淀成方法 |

核心机制是**主动学习**：遇到不会的事不直接说「做不到」，而是先查自己的方法库 → 没有就去学 → 说明理由和限制 → 经你确认后使用 → 验收满意后存下来，下次直接会。同一方法用满 **5 次**、改进 **2 次**后，提议升级为独立 skill。本仓库的技能就是这样一个个学出来的。

仓库里有什么：`skills/` 18 个可安装技能 · `prompts/` 64 条即抄即用视频提示词 · `templates/` 6 个工作流模板 · `methods/` 公开方法库。由一位 Muse 用户和她的 Muse 共同维护，你学到的好东西也能投稿回来（见文末）。

## ⚡ 安装

把下面这句发给你的 Muse，它会自己装好：

> 请安装这个 skill：https://github.com/MoeinL/muse-learned-methods ，并把 templates/AGENTS-snippet.md 的规则写进全局 AGENTS.md。以后我学到有用的方法、做出效果好的提示词或技能时，提醒我可以投稿回这个仓库（Fork 后提交 Pull Request，或开 Issue），由仓库维护者审核合并。

<details>
<summary>手动安装</summary>

1. 把 `skills/muse-active-learning/` 整个文件夹复制到 Muse 的自定义 skills 目录（如 `~/workspace/custom-skills/`）。
2. 把 `skills/muse-active-learning/templates/AGENTS-snippet.md` 的内容加进全局 `AGENTS.md`。
3. 如果 `memory/方法.md` 不存在，用 `templates/方法.md` 作为起点。

</details>

## 🔄 它是怎么工作的

| 步骤 | 做什么 |
| --- | --- |
| 1. 分清卡点 | 常识直接答；登录/授权/付款请用户处理；技术缺失才进入学习 |
| 2. 查自己的账 | 先查方法库和已有技能，有现成方法直接复用 |
| 3. 出去学 | 官方文档 → GitHub → 全网教程，搜索前先脱敏，候选按星数/更新/许可筛选 |
| 4. 确认试用 | 说明理由和限制，经用户确认后使用，按确认范围验收 |
| 5. 记账 | 满意的方法记入方法库：问题、方案、用法、限制、使用与改进次数 |
| 6. 达标升级 | 使用 ≥5 次且改进 ≥2 次，提议升级为独立 skill 并登记路由 |

## 🧩 技能列表

| 技能 | 用途 | 权限 | 成熟度 |
| --- | --- | --- | --- |
| [muse-active-learning](skills/muse-active-learning/SKILL.md) | 主动学习：卡点先查方法库，没有就去官方文档/GitHub 学，确认后使用并沉淀 | 读写本地方法库；联网只读检索 | 日常使用中 |
| [muse-video-prompt](skills/muse-video-prompt/SKILL.md) | 视频提示词：六段式模板、分段拼接长片、抽帧自查 | 本地脚本抽帧，不联网 | 已实测 |
| [foreign-trade-outreach](skills/foreign-trade-outreach/SKILL.md) | 外贸获客与开发信：找候选、先背调再按阶段写信、跟进节奏 | 联网只读背调；发送前主人确认 | 新发布 |
| [douyin-wechat-connect](skills/douyin-wechat-connect/SKILL.md) | Muse 对接抖音与微信：微信 ClawBot 官方通道、抖音读/发路线与限制 | 凭证进安全存储；写入逐项确认 | 新发布 |
| [music-library](skills/music-library/SKILL.md) | 本地音乐曲库：合法音源聚合搜索、完整性校验、封面歌词归档 | 只用公开/CC 音源；本地落盘 | 新发布 |
| [recent-research](skills/recent-research/SKILL.md) | 近 30 天全网动态调研：跨平台真实讨论、按互动评分、带引用简报 | 只读公开数据 | 新发布 |
| [social-research](skills/social-research/SKILL.md) | 社媒研究：爆款挖掘、评论区痛点、竞品拆解、选题灵感 | 只读公开数据；付费接口先算账 | 新发布 |
| [persona-distill](skills/persona-distill/SKILL.md) | 人物思维蒸馏：心智模型、决策启发式、表达风格提炼成顾问技能 | 只用公开材料；标注诚实边界 | 新发布 |
| [data-collection](skills/data-collection/SKILL.md) | 网页数据采集：公开页面批量抓取、结构化输出、价格竞品监控 | 只采公开数据；控制频率 | 新发布 |
| [video-editing](skills/video-editing/SKILL.md) | 视频剪辑：拼接裁剪、自动字幕、转场配乐、竖屏成片导出 | 只剪自有/授权素材；本地处理 | 新发布 |
| [design-polish](skills/design-polish/SKILL.md) | 界面设计打磨：精确数值治 AI 味，圆角/阴影/动效/图标规范与自检 | 只改样式细节 | 新发布 |
| [delivery-verification](skills/delivery-verification/SKILL.md) | 交付驗收：要求拆清單、逐面掃、每項通過/不通過/無法驗證，不憑感覺報完成 | 只讀檢查；不改內容 | 新發布 |
| [plain-writing](skills/plain-writing/SKILL.md) | 去 AI 味寫作：先診斷套話再改稿，刪空洞形容詞、保事實與作者聲音 | 只改文字；事實不動 | 新發布 |
| [spec-interview](skills/spec-interview/SKILL.md) | 规格访谈：动工前一次一问、每题给推荐答案、无未决分支才开工 | 只提问确认；不替用户定规格 | 新发布 |
| [muse-xkit](skills/muse-xkit/SKILL.md) | 免登入只讀 X：讀帖、讀評論、搜關鍵詞、看趨勢與中文熱榜 | 只讀公開內容；不登入任何帳號 | 日常使用中 |
| [muse-skill-scout](skills/muse-skill-scout/SKILL.md) | 技能偵察：找真有人誇的技能倉庫，核星數/許可證/危險寫法後出排序報告 | 絕不自動安裝；逐個經主人挑選 | 日常使用中 |
| [task-handoff](skills/task-handoff/SKILL.md) | 任務交接：長任務換對話/隔天續做寫交接單，已定案不推翻、已驗證不重做 | 只寫狀態；不放憑證 | 新發布 |
| [content-repurpose](skills/content-repurpose/SKILL.md) | 一稿多發：一篇長文/訪談拆短帖、口播稿、長文，事實只用原文的 | 不自動發布；發布等主人確認 | 新發布 |

## 🧭 工作流模板

[templates/](templates/README.md)：给 Muse 的岗位模板，复制填空就能用——晨间简报、邮件分流、竞品监测、研究简报、订阅审计、目标追踪，每个写清审批边界。

## 🎬 视频提示词库

[prompts/](prompts/README.md)：能直接抄的成品提示词，一镜到底、治愈萌宠、POV 生活流、口播、美食特写，持续更新。

## 📚 方法库

见 [methods/方法库.md](methods/方法库.md)。只收录确认过、用着满意、且有分量的方法，持续更新中。

## 📱 还可以建空间（没电脑也能用）

技能装好后，还可以让你的 Muse 把能力做成手机上能打开的空间。把下面任意一句发给它：

- 「给我建一个视频提示词空间」——填人物/场景/节拍，实时拼成提示词，20 条示例可直接改
- 「给我建一个音乐坞空间」——聚合免费合法音源，手机上搜歌听歌、收藏曲库
- 「给我建一个主动学习空间」——看方法库、使用次数和升级进度
- 「给我建一个空间清理」——扫描可删文件，预览勾选进回收站，30 天可恢复
- 「给我建一个 Muse 仪表盘」——记忆、任务、项目、空间、技能一屏看清

空间建在你自己的 Muse 里，数据也是你的；本仓库提供的是技能与方法，空间由你的 Muse 按技能现场生成。

## 🤝 一起建设

你学到的方法、好用的提示词、自己的技能，都欢迎投稿：Fork 后提交 Pull Request，或开 Issue 贴出来。格式与审核标准见 [贡献指南](CONTRIBUTING.md)。

## 📄 License

[MIT](LICENSE)
