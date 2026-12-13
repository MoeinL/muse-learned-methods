---
name: muse-xkit
description: 免登录只读 X（Twitter）：读帖、读评论、搜关键词、看趋势和中文热榜。用户贴 x.com 链接、问 X 上大家怎么说、找 Muse 技能相关帖子时用。
---

# muse-xkit（我们自己的适配版）

上游：Jonnyhlkw/muse-xkit（MIT，LICENSE 在本目录）。脚本 `scripts/xkit.py`，零第三方依赖，要 Python 3 和 curl。

## 我们的改动（安全）
- 关掉 Grok CLI 通道、Weir 付费通道、syndication 外部助手命令：不调用本机其它程序。
- 关掉 SearXNG 自启脚本：不自动执行本地脚本。
- 只剩公开只读通道：FxEmbed、Nitter 公开实例、Tavily/You/Exa 免 Key 索引、DuckDuckGo/Startpage（需本机 Tor，没有就自动跳过）、newsnow 热榜。

## 红线
- 永不登录任何 X 账号，不用 cookie，不发帖、不点赞、不关注。只读公开内容。
- 通道是第三方公开服务，可能失效；查不到就明说，不编帖子。
- 汇报时带上脚本输出的实际通道 `[xkit] channel=...`。
- 轻量用：单次搜索 count ≤ 10，不批量扒。

## 用法
```bash
python3 ~/workspace/custom-skills/muse-xkit/scripts/xkit.py status
python3 ~/workspace/custom-skills/muse-xkit/scripts/xkit.py search "Muse 技能" --count 10
python3 ~/workspace/custom-skills/muse-xkit/scripts/xkit.py read <x.com链接>
python3 ~/workspace/custom-skills/muse-xkit/scripts/xkit.py comments <x.com链接> --count 20
python3 ~/workspace/custom-skills/muse-xkit/scripts/xkit.py trends --count 20
python3 ~/workspace/custom-skills/muse-xkit/scripts/xkit.py hot douyin
```

## 路由
- 贴链接 → read；要评论 → comments；问 X 上怎么说/找技能帖 → search 后挑链接 read 深挖。
- 问热点 → trends / hot。
