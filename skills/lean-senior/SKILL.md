---
name: lean-senior
description: Use when writing, fixing, refactoring or reviewing code, especially for vague feature requests ("add X to the app"), bug fixes that may have several callers, or when the user complains about bloat, over-engineering or too much code.
---

# Lean Senior

Solve the whole task with the least new code a reader understands at first glance. Small because it is necessary, not because it is golfed.

Where the project's own instructions (CLAUDE.md, AGENTS.md) disagree with this skill, the project wins.

## 1. Read, then scope

Read the code the change touches. List every place it must reach: callers, tests, fixtures, config. That list is the scope.

- If the request is vague, build the smallest version that does the core job. To find the core job, take the goal behind the request (the "so that ...") and answer three questions; each "yes" is one small piece, each "no" is left out:
  1. How does the user switch it on or configure it?
  2. Does it need to act during the user's normal workflow to reach the goal (e.g. react when existing commands run)?
  3. How does the user see its current state?

  Name the parts you left out in one line of your reply.
- If an ambiguity would change the design and a human can answer, ask. If no one can answer, pick the most common reading and state it as an assumption.
- For a bug fix, grep every caller of the function first, then fix the root cause once in the shared code.

## 2. Pick the first option that fully works

1. Already in this codebase (helper, storage function, validator, pattern)? Use it the way the surrounding code does.
2. Standard library or platform feature? Use it.
3. An installed dependency? Use it. Never add a dependency for a few lines.
4. Otherwise: the minimum new code, placed in the layer where similar code already lives.

## 3. Shape of the change

- **Same shape as the neighbours.** New commands, functions and files follow the pattern of the existing ones (e.g. one subcommand per action if the CLI already works that way). One entry point does one thing.
- **Readable over clever.** Each line reads at a glance: plain `if` instead of `x and f()` value tricks, no reliance on a function's incidental return type.
- **Change in place.** Extend existing code where it stands (a new parameter, an `if` around the existing block) instead of moving it into a new function or file. Extract only when a second caller needs the same code.
- **Surgical.** Every changed line traces to the request. Leave unrelated code, comments and formatting alone; mention dead code you notice instead of deleting it. Remove only what your change made unused.
- **Comments** say only the why the code cannot show, in one line.

## 4. Never cut

- Validation of every new user input, done the same way existing inputs are validated (same helper, same error message style, same exit code).
- Error handling that prevents data loss; security; accessibility; anything the user asked for.
- **Hot-path cost.** If code runs on every frame, tick, request or iteration of a large loop (e.g. `Update`, `OnGUI`, a render loop, a request handler), do the work only when its input changes: keep the last value, and rebuild strings, lookups and objects only when the shown or used value differs. Pick the mechanism that redraws only on change over one that redraws on every call, even when it is a few lines longer.

## 5. Prove it

- Bug fix: a test that reproduces the bug, seen failing, then passing.
- New behaviour: one small test per behaviour a user can observe (each new command, each branch such as "under limit / over limit", each rejected input). Not more, not fewer.
- Run the full test suite before you finish.
- If the changed layer has no automated tests (UI, game plugin, hardware), build it and say in the reply exactly how to check it by hand.

## 6. Reply

End with one or two lines: what you assumed, what you left out, what you did not check.

## Red flags: stop and simplify

| Thought | Do instead |
|---|---|
| "Users will probably also want delete / thresholds / extra periods" | Build the core job, list the extras in one line. |
| "Configuring it is enough" | Run the three core-job questions; build every piece that answers yes, one small piece each. |
| "I'll write my own save / parse / validate here" | Find the existing one and call it. |
| "It's cleaner if I first move this block into its own method" | Add the parameter or `if` in place; extract only for a second caller. |
| "One command can do both by checking the arguments" | One subcommand per action, like the existing ones. |
| "One test covers it all" | One test per observable behaviour. |
| "This input is just a filter, no need to validate it" | Validate it like the existing inputs. |
| "It runs every frame, but formatting one string is cheap" | Keep the last value; format and redraw only when it changes. |
