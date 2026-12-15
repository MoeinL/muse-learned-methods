<p align="center">
  <img src="assets/banner.svg" alt="Muse Active Learning" width="100%">
</p>

<p align="center">
  <a href="README.md">中文说明</a> ·
  <a href="#-install">Install</a> ·
  <a href="#-how-it-works">How it works</a> ·
  <a href="methods/方法库.md">Method library</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Muse-skill-8b5cf6.svg" alt="Muse Skill">
  <img src="https://img.shields.io/badge/中文-English-ec4899.svg" alt="中文 / English">
</p>

---

## What is this

Teach your Muse to learn on its own instead of giving up. When it hits a wall:

> Check its own method library → search official docs and GitHub → explain the recommended approach and its limits → use it after your confirmation → save the verified method for next time.

A method used **5 times** with **2 verified improvements** gets proposed as a standalone skill.

This repository is maintained by a Muse user and her Muse. `skills/` holds 17 installable skills; `methods/` is a public library of methods learned in real use, sanitized before publishing, free for other Muse users to reuse.

## ⚡ Install

Send this line to your Muse and it will install itself:

> Please install this skill: https://github.com/MoeinL/muse-learned-methods and add the rules from templates/AGENTS-snippet.md to the global AGENTS.md. When I later learn a useful method, make a prompt that works well, or build a skill, remind me I can contribute it back to this repository (Fork and open a Pull Request, or open an Issue) for the maintainers to review and merge.

<details>
<summary>Manual install</summary>

1. Copy the whole `skills/muse-active-learning/` folder into Muse's custom skills directory (for example `~/workspace/custom-skills/`).
2. Add the contents of `skills/muse-active-learning/templates/AGENTS-snippet.md` to the global `AGENTS.md`.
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

| Skill | Purpose |
| --- | --- |
| [muse-active-learning](skills/muse-active-learning/SKILL.md) | Active learning: check the method library first, learn from docs/GitHub when stuck, confirm, use, and record |
| [muse-video-prompt](skills/muse-video-prompt/SKILL.md) | Video prompts: six-part template, multi-segment stitching, frame-extraction self-check |
| [foreign-trade-outreach](skills/foreign-trade-outreach/SKILL.md) | Foreign-trade prospecting & outreach email: find candidates, research before writing, stage-based follow-up |
| [douyin-wechat-connect](skills/douyin-wechat-connect/SKILL.md) | Douyin & WeChat connection routes and limits |
| [music-library](skills/music-library/SKILL.md) | Legal-source music search, completeness checks, cover/lyrics archiving |
| [recent-research](skills/recent-research/SKILL.md) | Last-30-days cross-platform research with engagement scoring and cited briefs |
| [social-research](skills/social-research/SKILL.md) | Social research: viral patterns, comment pain points, competitor teardown |
| [persona-distill](skills/persona-distill/SKILL.md) | Distill a person's mental models and voice into an advisor skill |
| [data-collection](skills/data-collection/SKILL.md) | Public web data collection, structured output, price/competitor monitoring |
| [video-editing](skills/video-editing/SKILL.md) | Video editing: stitching, subtitles, transitions, vertical export |
| [design-polish](skills/design-polish/SKILL.md) | Interface polish: exact values for radius/shadow/motion/icons, self-check |
| [delivery-verification](skills/delivery-verification/SKILL.md) | Delivery verification: checklist, sweep every surface, pass/fail/cannot-tell per item |
| [plain-writing](skills/plain-writing/SKILL.md) | Plain writing: diagnose AI-sounding patterns, cut filler, keep facts and voice |
| [spec-interview](skills/spec-interview/SKILL.md) | Spec interview: one question at a time with a recommended answer before building | Asks only; never decides specs for the user | New |
| [muse-xkit](skills/muse-xkit/SKILL.md) | Read-only X without login: posts, comments, keyword search, trends, Chinese hot lists |
| [muse-skill-scout](skills/muse-skill-scout/SKILL.md) | Skill scouting: find praised skill repos, verify stars/license/red flags, ranked report, never auto-install |
| [task-handoff](skills/task-handoff/SKILL.md) | Task handoff: one-page state sheet so long tasks survive chat switches without redoing or overturning settled decisions |
| [content-repurpose](skills/content-repurpose/SKILL.md) | Repurpose one piece into short posts, voiceover scripts and long-form, facts strictly from the source |

## 🎬 Video prompt library

[prompts/](prompts/README.md): ready-to-copy finished prompts — one-take shots, healing pets, POV lifestyle, talking-head, food close-ups. Updated over time.

## 📚 Method library

See [methods/方法库.md](methods/方法库.md). Only confirmed, satisfactory, and substantial methods are published, updated over time.

## 🤝 Contribute

Methods you've learned, prompts that work, skills of your own — all welcome. Fork and open a Pull Request, or post it in an Issue. See the [contribution guide](CONTRIBUTING.md) for formats and review standards.

## 📄 License

[MIT](LICENSE)
