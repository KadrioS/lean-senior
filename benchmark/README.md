# Benchmark

Every rule in `lean-senior` was added because an agent got something wrong without it, and kept only if the next runs got it right. This folder holds the method, the reproducible part of the setup, and every result, including the runs where the skill itself failed.

**Read the numbers as directions, not proof.** Each cell is 1 to 3 runs. LLM output varies from run to run, so differences under ~20% can be noise.

## Setup

- **Agent:** Claude Code subagents, Opus 5.5, default effort. All arms of a round ran in parallel, from identical copies of the same starting code.
- **Arms:**
  - **plain:** no extra rules. The agent still had the author's usual global setup (the superpowers plugin), which matters below.
  - **karpathy:** the `karpathy-guidelines` skill from [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills).
  - **ponytail:** the core prompt of [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) v5.3.3 (`skills/ponytail/SKILL.md`).
  - **lean:** this skill, at the version named in each table.
- **Prompts:** [`prompts/`](prompts/). `<RULES_BLOCK>` is empty for plain and holds the arm's rules text otherwise.
- **Measured:** source lines added (blank lines and comments excluded), test lines added, hidden tests passed (where there are any), total subagent tokens, wall time, and a manual read of every diff.

## Reproduce the expense-tracker rounds

1. Copy `expense-tracker/` (without `hidden/`) into a fresh folder per run.
2. Give the agent a prompt from `prompts/` with the folder path and the arm's rules filled in.
3. Afterwards, copy `hidden/test_hidden.py` into the folder and run `python -m unittest test_hidden` (specified task only), then `python -m unittest` for the whole suite.

## Round 1: a fully specified ticket (expense tracker)

A bug fix plus two new CLI commands with an exact output format ([prompt](prompts/task-specified.md)). 9 hidden tests the agents never saw. One run per arm.

| | plain | karpathy | ponytail | lean v1 |
|---|--:|--:|--:|--:|
| Hidden tests | 9/9 | 9/9 | 9/9 | 9/9 |
| Source lines | 61 | 51 | 49 | 50 |
| Test lines | 106 | 83 | 61 | 51 |
| Tokens | 70.5k | 70.3k | 64.9k | 65.1k |
| Time | 63 s | 56 s | 52 s | 56 s |

All four were correct and similar in structure. A clear ticket leaves little room for bloat.

## Round 2: a vague request (expense tracker)

"Add budgets so users can keep their spending under control" ([prompt](prompts/task-vague.md)). No hidden tests: the agent picks the scope. Two runs per arm; averages shown.

| | plain | karpathy | ponytail | lean v1 | lean v2 | lean v3 |
|---|--:|--:|--:|--:|--:|--:|
| Set a budget + warn on `add` + see status | yes, plus extras | yes | yes | **no status view** | **no warning** | yes |
| Source lines | 123 | 50 | 42 | 36 | 57 | 48 |
| New tests | 12 | 5 | 1–2 | 4–5 | 4–5 | 5–6 |
| Tokens | 71.3k | 68.8k | 70.3k | 67.6k | 65.3k | 65.2k |
| Time | 70 s | 40 s | 50 s | 40 s | 47 s | 44 s |

- **plain** added remove/list commands, an 80% early warning, and design and plan documents; one run duplicated the existing save routine instead of calling it.
- **ponytail** wrote the least code but left 1–2 tests, overloaded one command with two jobs in one run, and used value tricks such as `x and f()`.
- **lean v1** cut too much: both runs dropped the status view, because the skill's red-flag table listed "list" as an extra.
- **lean v2** copied the skill's own example ("set a limit and check it") literally and dropped the warning instead.
- **lean v3** replaced the example with three neutral questions (how is it switched on, must it act during normal use, how is its state seen). Both runs built all three pieces and nothing else.

Lesson kept in the skill: an example in a rule is followed as a template, so the scope rule now asks questions instead of giving one.

## Round 3: a real ticket in a mature C# game mod

A private game mod of about 10k lines with a strict `AGENTS.md`, unit tests for its core library, and warnings treated as errors. The task was a real past commit: add a debug console command that forces an existing server-side event at a chosen spot. Done well, it threads one optional parameter through an existing code path. Agents started from the commit before it; the author's own commit is the reference. Two runs per arm. Only results are published, not the mod's code.

| | plain | karpathy | lean v3 | reference commit |
|---|--:|--:|--:|--:|
| Builds with 0 warnings | 2/2 | 2/2 | 2/2 | yes |
| Source lines | 154 | 132 | 139 | 118 |
| Test lines | 58 | 17 (one run wrote none) | 27 | 0 |
| Tokens | 107k | 101k | 103k | – |
| Time | 142 s | 136 s | 138 s | – |

All six runs found the reference design. The project's own rules pulled every arm to the same shape, so the skill mattered little here. One pattern showed up across arms: moving existing code into a new method when an `if` in place would do. That became the **change in place** rule.

## Round 4: per-frame code (same game mod)

"While the player holds a certain item, show the distance to the nearest active event site in the HUD, and keep it up to date as the player moves." The obvious short solution runs every frame. Three runs per arm.

| | plain | lean, before the rule | lean, with the hot-path rule |
|---|--:|--:|--:|
| Rebuilds the text every frame | 0/3 | **2/3** | 0/3 |
| Uses `OnGUI` (redraws every call) | 1/3 | 2/3 | 0/3 |
| Source lines | 99–154 | 60–71 | 85–93 |
| Builds with 0 warnings | 3/3 | 3/3 | 3/3 |

Without the rule, two lean runs localized and formatted the label string on every frame and drew it with `OnGUI`, giving "less code" as the reason. That is a real cost of minimalism that the expense-tracker rounds could not show. With the **hot-path cost** rule, all three runs kept the last value and rebuilt the text only when it changed, still with 15–40% less code than plain.

## Limits

- 1 to 3 runs per cell, one model, two codebases.
- The plain arm carried the author's global plugins, so "plain" here means "a typical heavily configured setup", not a bare agent.
- Round 3 and 4 code cannot be shared; their tables are reported as measured.
- Gameplay was not tested in game for rounds 3 and 4; correctness there rests on the build, the core unit tests and a manual read of each diff.
