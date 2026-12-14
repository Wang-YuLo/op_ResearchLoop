# ResearchLoop

Investigate a research question, look for earlier work, and test ideas against real evidence. Claude Code and Codex share one skill with 23 commands.

## Try it now

These two help commands need no edits. Use the one for your tool.

**Claude Code**

```text
/ResearchLoop help
```

**Codex**

```text
$ResearchLoop help
```

## How to fill in a command

**⟦Replace this field⟧** marks information you supply. Replace the entire box, including both brackets. Keep the fixed text exactly as shown. Separate the prefix, command, options and your input with spaces. Quote file paths that contain spaces.

| Tool | Fixed text | Replace this part |
|---|---|---|
| Claude Code | `/ResearchLoop audit` | **⟦your exact novelty claim and cutoff date⟧** |
| Codex | `$ResearchLoop audit` | **⟦your exact novelty claim and cutoff date⟧** |

**Completed example · ready to run in Claude Code**

```text
/ResearchLoop audit --local-only Use this fictional excerpt only. Our paper claims we were the first to halve the review interval after every wrong answer. Consider prior work through December 31, 2025. Paper A (2022), page 7, says "After each wrong answer, multiply the review interval by 0.5." Give the verdict, grade and reason.
```

**Completed example · ready to run in Codex**

```text
$ResearchLoop audit --local-only Use this fictional excerpt only. Our paper claims we were the first to halve the review interval after every wrong answer. Consider prior work through December 31, 2025. Paper A (2022), page 7, says "After each wrong answer, multiply the review interval by 0.5." Give the verdict, grade and reason.
```

Expect **REFUTED · G1**. The earlier paper uses the same rule. A single verified example can defeat a first-use claim even when coverage is limited. See [grades and verdicts](references/novelty-audit.md#coverage-and-verdict).

## Command reference

Start each row with `/ResearchLoop` in Claude Code or `$ResearchLoop` in Codex. Add the fixed command, then your input. If the relevant material is already in the conversation, you can refer to it by name.

### Investigate a question

| Fixed command | Your input | Result |
|---|---|---|
| `help` | None, or **⟦command name⟧** | Menu or instructions for one command |
| `init` | **⟦research goal, constraints and success criterion⟧** | Scope, baseline, budget and checkpoints |
| `search` | **⟦topic, dates and source limits⟧** | Search log and deduplicated sources |
| `map` | **⟦topic or collection of papers⟧** | Evidence graph and conflicting findings |
| `gaps` | **⟦field and unresolved question⟧** | Ranked leads and checked gaps |
| `audit` | **⟦novelty claim and cutoff date⟧** | Coverage grade, verdict and defensible wording |
| `compare` | **⟦two methods, equations or papers⟧** | Feature comparison and a distinguishing test |
| `challenge` | **⟦claim or explanation to try to disprove⟧** | Strongest counterevidence |
| `update` | **⟦previous audit and new scope or evidence⟧** | Old and revised decisions |

### Develop and test ideas

| Fixed command | Your input | Result |
|---|---|---|
| `invent` | **⟦problem, current approach and constraints⟧** | Alternative mechanisms and cheap tests |
| `debate` | **⟦proposals and decision criteria⟧** | Disagreements and a deciding test |
| `blindspots` | **⟦study, assumptions or results to inspect⟧** | Eight checks and corrective tests |
| `plan` | **⟦hypothesis, baseline, data and metric⟧** | A registered plan without executing it |
| `run` | **⟦trial ID or protocol and accessible data⟧** | Actual observations or a precise blocker |
| `verify` | **⟦trial ID or original plan and result⟧** | Reliability decision and control checks |
| `score` | **⟦reviewed trial IDs or results⟧** | Evidence for six scores and any justified total |

### Continue a study

| Fixed command | Your input | Result |
|---|---|---|
| `learn` | **⟦trial findings or anomalies⟧** | Revised beliefs and open questions |
| `reflect` | **⟦study history or stalled approach⟧** | A controlled test of a process change |
| `loop` | **⟦research objective, data and limits⟧** | A bounded research cycle |
| `status` | None in the current session | Read-only progress and unfinished work |
| `resume` | **⟦earlier handoff⟧** or use the journal option below | Recovery before further work |
| `report` | **⟦study or results and intended audience⟧** | Findings, limitations and next decisions |

### Fit the skill to your project

| Fixed command | Your input | Result |
|---|---|---|
| `customize` | **⟦everything your project must check, in your own words⟧** | Which requirements are already built in, and which were pinned for your project |

## Project checks

You do not need to know which checks ResearchLoop already performs. Describe everything your project needs to verify. The skill compares each item with its built-in checks. It passes only the missing or stricter ones to [AddInstructions](https://github.com/Wang-YuLo/op_AddInstructions), which pins them as hard rules in your project's `CLAUDE.md` or `AGENTS.md`. Other projects are unaffected. Install AddInstructions first; without it, ResearchLoop lists the rules for you to add.

**Completed example · ready to run in Claude Code**

```text
/ResearchLoop customize Every result must use a held-out test set, use at least 5 random seeds, report each hospital site separately, and include a power analysis before the trial.
```

A typical answer reports the held-out test set as already built in, the 5 seeds as stricter than the built-in check, and the per-site results and power analysis as new. AddInstructions then pins those three. From then on ResearchLoop reports each relevant rule as passed, failed or not checked.

If you list requirements while using another command, the skill applies the missing ones in that run and asks before pinning them. Add `--dry-run` to see the result without writing anything. To view or remove pinned rules, use AddInstructions. See [project checks](references/project-checks.md).

## Options

Insert options after the command and before the research question. Omit options you do not need.

| Fixed option | Value to supply | Effect |
|---|---|---|
| `--local-only` | None | Restrict evidence to local or supplied material |
| `--dry-run` | None | Plan without searches, writes, agent work or execution |
| `--agents` | None | Request independent agents during a debate or cycle |
| `--rounds` | **⟦positive integer⟧** | Limit a loop or resume invocation. Defaults to one attempt |
| `--journal` | **⟦path to your study’s .jsonl file⟧** | Keep a local record across sessions |

## Start and resume a study

These are templates. Use the same journal path for the same study. Use an absolute path if the two tools start in different directories. Choose a new path when starting a different objective. The examples deliberately show both tools so you can switch between them.

| Step | Fixed text and fields to replace |
|---|---|
| Start in Claude Code | `/ResearchLoop loop --rounds` **⟦number of attempts⟧** `--journal` **⟦new journal path⟧** **⟦research question and data limits⟧** |
| Inspect in Codex | `$ResearchLoop status --journal` **⟦existing journal path⟧** |
| Continue in Codex | `$ResearchLoop resume --journal` **⟦existing journal path⟧** `--rounds` **⟦number of additional attempts⟧** |
| Summarize in Claude Code | `/ResearchLoop report --journal` **⟦existing journal path⟧** **⟦intended audience⟧** |

Without a journal, use the current conversation or request a handoff before closing it. Journal files live in your working project. Use one writer at a time. See [journal records and recovery](references/memory.md).

## Installation

Copy `SKILL.md`, `README.md`, the complete `references/` directory and `scripts/` into the personal skill directory for each tool. Keep `SKILL.md` directly inside `ResearchLoop`. The paths below use `~` for your home directory.

| Tool | Personal skill directory |
|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/ResearchLoop/` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/ResearchLoop/` |

If Codex already lists a copy under `~/.codex/skills/ResearchLoop/`, update that copy in place. Use one installation per tool. Start a fresh session and try the help command above. Both tools read [SKILL.md](SKILL.md) and load individual guides as required. A local installation does not upload the skill to Claude.ai.

The optional [Python helper](scripts/check_audit.py) needs Python 3.9+ and the standard library. It checks [audit records](references/novelty-audit.md#json-records) and maintains the journal. Earlier installations kept this script in the root. Update any shell shortcuts to point to `scripts/check_audit.py`.

Searches, execution and independent agents depend on the host's tools and permissions. A single-model review is identified as such. ResearchLoop runs during the active session. It does not start a background service.

## License

[MIT](LICENSE) © 2026 Wang-YuLo
