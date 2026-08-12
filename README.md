# Yvictor Skills

[Agent Skills](https://agentskills.io) for AI agents. A collection of development workflow skills born from real-world experience building software with AI coding agents.

These skills capture hard-won patterns — the kind of things you learn after watching AI agents produce PRs that look good but aren't merge-ready. Instead of repeating the same review feedback across sessions, encode it once as a skill and let every future session benefit.

## Available Skills

| Skill | Description |
|-------|-------------|
| [review-driven-development](skills/review-driven-development/) | Issue-to-merge workflow with iterative review cycles that produce merge-ready PRs |
| [taiwan-market-rules](plugins/taiwan-market-rules/skills/taiwan-market-rules/) | Routes and compares Taiwan market rules across TWSE, TPEx, and TAIFEX |
| [twse-market-rules](plugins/taiwan-market-rules/skills/twse-market-rules/) | TWSE centralized-market and broker operation manual knowledge |
| [tpex-market-rules](plugins/taiwan-market-rules/skills/tpex-market-rules/) | TPEx listed OTC, emerging, bond, protocol, and broker-system knowledge |
| [taifex-market-rules](plugins/taiwan-market-rules/skills/taifex-market-rules/) | TAIFEX futures/options trading, clearing, market-data, and protocol knowledge |
| [hermes-tweet](plugins/hermes-tweet/skills/hermes-tweet/) | Hermes Agent X/Twitter plugin guidance for Xquik read-first workflows and approval-gated actions |

### review-driven-development

AI agents are great at generating code, but PRs are rarely merge-ready on the first try. Pattern violations, inconsistent error handling, missing edge cases — these slip through because the agent doesn't review its own work against the codebase's actual conventions.

This skill builds an **iterative review cycle** into the development workflow. The agent reviews its own PR using multiple independent reviewers, posts findings to the PR, fixes issues, and re-reviews until the verdict is APPROVE. By the time you see the PR, it's already been through N rounds of automated review.

```
Issue → Research → Plan → Implement → PR → Review ⟲ Fix → APPROVE → Merge
                                            ↑________________↩ (repeat until clean)
```

6 phases: Issue Research → Plan + Worktree → Implementation → Commit + PR → Review Cycle → Merge + Cleanup

Supports multiple reviewer strategies (agent, `codex exec`, `claude -p`), works with GitHub and GitLab, and composes with TDD, BDD, and other methodology skills.

## Installation

### npx skills (all agents)

Installs to all supported agents (Codex, Claude Code, Cursor, Cline, Gemini CLI, Amp, and 30+ more):

```bash
npx skills add yvictor/skills --all
```

### Claude Code (plugin)

```bash
claude plugins marketplace add yvictor/skills
claude plugins install dev-workflow@yvictor-skills
claude plugins install taiwan-market-rules@yvictor-skills
claude plugins install hermes-tweet@yvictor-skills
```

### Codex (plugin)

```bash
codex plugin marketplace add yvictor/skills
codex plugin add dev-workflow@yvictor-skills
codex plugin add taiwan-market-rules@yvictor-skills
codex plugin add hermes-tweet@yvictor-skills
```

### Manual

```bash
git clone https://github.com/Yvictor/skills.git
cp -r skills/plugins/taiwan-market-rules/skills/<skill-name> ~/.your-agent/skills/
cp -r skills/plugins/hermes-tweet/skills/hermes-tweet ~/.your-agent/skills/
```
