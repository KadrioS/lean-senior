# lean-senior

A coding skill for AI agents: **the least new code a reader understands at first glance.** Small because it is necessary, not because it is golfed.

It works the way a careful senior developer does: read first, reuse what exists, build the core of a vague request and say what was left out, change code where it stands, and never trade away validation, data safety or hot-path performance to save a few lines.

## Install

**Claude Code**, as two prompts:

```
/plugin marketplace add KadrioS/lean-senior
```
```
/plugin install lean-senior@lean-senior
```

Or copy [`skills/lean-senior/`](skills/lean-senior/) into `~/.claude/skills/`.

**Other agents** (Codex, Cursor, Copilot, Windsurf, …): copy [`AGENTS.md`](AGENTS.md) into your project, or paste it into the rules file your agent reads.

Your project's own instructions always win: if your `CLAUDE.md` or `AGENTS.md` says otherwise, the agent follows the project.

## What it asks of the agent

1. **Read, then scope.** List every place the change must reach. For a vague request, find the core job with three questions: how is it switched on, must it act during normal use, how is its state seen. Build those pieces, name the rest in one line.
2. **Pick the first option that fully works:** existing code in this repo, then the standard library or platform, then an installed dependency, and only then new code.
3. **Shape of the change:** same shape as the neighbouring code, readable over clever, change in place instead of extracting, surgical.
4. **Never cut:** validation of new input, error handling that prevents data loss, security, accessibility, and hot-path cost (work in a per-frame or per-request path happens only when its input changes).
5. **Prove it:** a failing test for a bug, one small test per observable behaviour, or exact manual steps where a layer has no tests.
6. **Reply** with what was assumed, left out and not checked.

The full text is short: [`skills/lean-senior/SKILL.md`](skills/lean-senior/SKILL.md).

## How it was made

Each rule exists because an agent failed without it in a side-by-side run, and stayed only once the next runs passed. The four rounds compared no extra rules, [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills), [ponytail](https://github.com/DietrichGebert/ponytail) and this skill.

| Round | What it showed |
|---|---|
| A fully specified ticket | All arms correct (9/9 hidden tests); little room for bloat. |
| A vague request ("add budgets") | No extra rules: ~2.5× the code, with unrequested features. Early versions of this skill cut too far, which led to the three scope questions. |
| A real ticket in a mature game mod | Every arm found the reference design; the project's own rules mattered more than any skill. Unneeded method extraction led to **change in place**. |
| Per-frame HUD code | Without a rule, 2 of 3 runs rebuilt a string every frame "for less code". With the **hot-path** rule: 0 of 3. |

Full tables, prompts and the reproducible expense-tracker project: [`benchmark/`](benchmark/). The sample is small (1–3 runs per cell); treat the numbers as directions.

## Credits

Built on ideas from two MIT-licensed projects: the reuse order and the "never cut" list from [ponytail](https://github.com/DietrichGebert/ponytail) by Dietrich Gebert, and the surgical-change and assumption rules from [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills). Their notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## License

[MIT](LICENSE)
