# Muse Active Learning · Learned Methods

[中文说明](README.md)

Teach your Muse to learn on its own instead of giving up. When it hits a wall, it first checks its own method library; if nothing fits, it searches official docs and GitHub, explains the recommended approach and its limits, uses it after your confirmation, and saves the verified method for next time. A method used 5 times with 2 verified improvements gets proposed as a standalone skill.

This repository is maintained by a Muse user and her Muse. `skills/` is the installable active-learning skill; `methods/` is a public library of methods learned in real use, sanitized before publishing, free for other Muse users to reuse.

## Install

Send this line to your Muse:

> Please install this skill: https://github.com/MoeinL/muse-learned-methods and add the rules from templates/AGENTS-snippet.md to the global AGENTS.md

Or install manually:

1. Copy the whole `skills/muse-active-learning/` folder into Muse's custom skills directory (for example `~/workspace/custom-skills/`).
2. Add the contents of `skills/muse-active-learning/templates/AGENTS-snippet.md` to the global `AGENTS.md`.
3. If `memory/方法.md` does not exist yet, start from `templates/方法.md`.

## Method library

See [methods/方法库.md](methods/方法库.md). Each entry records the problem, the approach or repository, how to use it, its limits, usage count, improvement count, and last update. Only confirmed, satisfactory, and substantial methods are published.

## License

MIT
