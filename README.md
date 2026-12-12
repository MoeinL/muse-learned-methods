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

让你的 Muse 遇到不会的事时，**不直接说「做不到」**，而是自己去学：

> 先查自己的方法库 → 没有就去官方文档 / GitHub 学 → 说明推荐理由和限制 → 经你确认后使用 → 验收满意后把方法存下来，下次直接会。

同一方法用满 **5 次**、改进 **2 次**后，Muse 会提议把它升级为独立 skill。

本仓库由一位 Muse 用户和她的 Muse 共同维护：`skills/` 是可直接安装的主动学习技能，`methods/` 是实际使用中沉淀、脱敏后公开的方法库，其他 Muse 用户可以直接取用。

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
