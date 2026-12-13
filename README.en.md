<p align="center">
  <img src="assets/banner.svg" alt="Muse Active Learning" width="100%">
</p>

<p align="center">
  <a href="README.md">中文说明</a> ·
  <a href="#-install-one-shot">Install</a> ·
  <a href="#-skills">Skills</a> ·
  <a href="methods/方法库.md">Method library</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Muse-skill-8b5cf6.svg" alt="Muse Skill">
  <img src="https://img.shields.io/badge/中文-English-ec4899.svg" alt="中文 / English">
</p>

---

## What is this

**One line: a skill pack for Muse. Install it once and your Muse learns new abilities on its own, plus you get 15 ready-made skills, 64 video prompts, and 6 workflow templates.**

No code, no computer needed. Send the install line below to your Muse and it installs everything itself.

Core idea — **active learning**: instead of giving up, your Muse checks its method library → learns from official docs/GitHub → explains the approach and limits → uses it after your confirmation → saves the verified method for next time.

What's inside: `skills/` 15 installable skills · `prompts/` 64 ready-to-copy video prompts · `templates/` 6 workflow templates · `methods/` public method library. No duplicates: each thing lives in one place, linked elsewhere.

## ⚡ Install (one-shot)

Send this line to your Muse:

> Please install this whole skill pack in one go: https://github.com/MoeinL/muse-learned-methods . Install every skill under skills/ into my custom-skills directory, add the rules from templates/AGENTS-snippet.md to the global AGENTS.md, keep methods/ (100-skill learning cards and notes) as reference, and make prompts/ ready to use. Test a trigger phrase in a fresh chat afterwards. When I later learn a useful method, make a prompt that works well, or build a skill, remind me I can contribute it back to this repository (Fork and open a Pull Request, or open an Issue) for the maintainers to review and merge.

<details>
<summary>Manual install</summary>

1. Copy each folder under `skills/` into Muse's custom skills directory (for example `~/workspace/custom-skills/`).
2. Add the contents of `templates/AGENTS-snippet.md` to the global `AGENTS.md`.
3. If `memory/方法.md` does not exist yet, start from `templates/方法.md`.

</details>

## 🔄 How it works

| Step | What happens |
| --- | --- |
| 1. Classify | Common sense answered directly; login/payment handed to the user; only technical gaps trigger learning |
| 2. Check memory | Reuse confirmed methods from the library and existing skills first |
| 3. Go learn | Official docs → GitHub → web tutorials, secrets redacted before searching, candidates screened by stars/recency/license |
| 4. Confirm & try | Explain reasoning and limits, use after confirmation, verify against the agreed scope |
| 5. Record | Save satisfactory methods: problem, approach, usage, limits, usage and improvement counts |
| 6. Upgrade | At 5 uses and 2 improvements, propose a standalone skill and register its routing |

## 🧩 Skills

### 📚 Learning & discovery

| Skill | Purpose | Permissions | Maturity |
| --- | --- | --- | --- |
| 🧠 [muse-active-learning](skills/muse-active-learning/SKILL.md) | Active learning: check library first, learn when stuck, confirm, use, record | Local method library; read-only web | In daily use |
| 🐦 [muse-xkit](skills/muse-xkit/SKILL.md) | Read X without login: posts, comments, keyword search, trends, Chinese hot list | Public read-only channels; no login/cookie | Tested |
| 🔭 [muse-skill-scout](skills/muse-skill-scout/SKILL.md) | Find praised skill repos on X: verify engagement, stars, license, scan for risky code | Read-only; never auto-installs | New |

### 🔍 Research & collection

| Skill | Purpose | Permissions | Maturity |
| --- | --- | --- | --- |
| 🗓️ [recent-research](skills/recent-research/SKILL.md) | Last-30-days research across platforms, scored by engagement, cited brief | Public data, read-only | New |
| 📱 [social-research](skills/social-research/SKILL.md) | Social research: viral posts, comment pain points, competitor teardown | Public data, read-only | New |
| 🕸️ [data-collection](skills/data-collection/SKILL.md) | Web data collection: bulk public pages, structured output, price monitoring | Public data only; rate-limited | New |
| 🎭 [persona-distill](skills/persona-distill/SKILL.md) | Distill a person's mental models and decision heuristics into an advisor skill | Public material only | New |

### 🎬 Content creation

| Skill | Purpose | Permissions | Maturity |
| --- | --- | --- | --- |
| 🎥 [muse-video-prompt](skills/muse-video-prompt/SKILL.md) | Video prompts: six-part template, multi-segment stitching, frame self-check | Local scripts; no network | Tested |
| ✂️ [video-editing](skills/video-editing/SKILL.md) | Video editing: cuts, auto subtitles, transitions, vertical export | Own/licensed footage; local | New |
| 🎵 [music-library](skills/music-library/SKILL.md) | Music library: legal sources, integrity check, cover/lyrics archive | Public/CC sources only | New |
| ✨ [design-polish](skills/design-polish/SKILL.md) | UI polish: precise values for radius/shadow/motion/icons, self-check | Style details only | New |
| ✅ [delivery-verification](skills/delivery-verification/SKILL.md) | Delivery verification: checklist, sweep every surface, pass/fail/cannot-tell | Read-only checks | New |
| ✍️ [plain-writing](skills/plain-writing/SKILL.md) | Plain writing: diagnose AI-sounding patterns, keep facts and voice | Text only; facts unchanged | New |

### 💼 Business & connections

| Skill | Purpose | Permissions | Maturity |
| --- | --- | --- | --- |
| ✉️ [foreign-trade-outreach](skills/foreign-trade-outreach/SKILL.md) | Foreign-trade prospecting & outreach: research first, stage-based emails | Read-only research; confirm before sending | New |
| 💬 [douyin-wechat-connect](skills/douyin-wechat-connect/SKILL.md) | Connect Douyin & WeChat: official routes and limits | Secure credential storage; confirm writes | New |

## 🧭 Workflow templates

[templates/](templates/README.md): copy-and-fill job templates — morning brief, email triage, competitor watch, research brief, subscription audit, goal tracking.

## 🎬 Video prompt library

[prompts/](prompts/README.md): 64 ready-to-copy prompts — one-take shots, healing pets, POV lifestyle, talking-head, food close-ups.

## 📚 Method library

See [methods/方法库.md](methods/方法库.md), including the 100-skill learning cards and full notes. Only confirmed, substantial methods; each lives in one place.

## 🤝 Contribute

Methods you've learned, prompts that work, skills of your own — all welcome. Fork and open a Pull Request, or post it in an Issue. See the [contribution guide](CONTRIBUTING.md).

## 📄 License

[MIT](LICENSE)
