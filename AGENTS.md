# Guide for agents

This file explains how to change agent-ready-repo without breaking the skill or its packages.

## What the repository holds

A skill in the [Agent Skills](https://agentskills.io/specification) format, written in Markdown, with no build step. `skills/agent-ready-repo/SKILL.md` is the prompt that agents read.

The skill must stay portable: no instruction may tie it to one or two tools.

## Key files

- `skills/agent-ready-repo/SKILL.md` is the source. It holds the YAML header, the nine principles of the method, the five-step workflow and the limits.
- `skills/agent-ready-repo/assets/` holds the templates the skill copies into teams' repositories. A template must never be named exactly `AGENTS.md` or `CLAUDE.md`: once the skill is installed, the tool would load it as real instructions.
- `skills/agent-ready-repo/references/` holds the interview and the examples. `example-cartes-modeles.md` quotes the private repository `infoclimat-labs/cartes-modeles` with its maintainer's approval. Add no new excerpt without the same approval.
- `README.md` explains the method, installation and use.
- `CHANGELOG.md` keeps the release notes, newest first.
- `.claude-plugin/plugin.json` describes the Claude Code plugin; its skills are found in `skills/`.
- `.claude-plugin/marketplace.json` lets users add this repository as a Claude Code marketplace.
- `scripts/validate.py` checks the rules below that can be checked. CI runs it on every push and every PR.

## Rules for changes

- **Principles**: `SKILL.md` and the "The method in brief" section of the README list the same principles, in the same order. A principle added, removed or moved changes both. The validator compares their count.
- **Version**: the same version appears in `.claude-plugin/plugin.json` and in the first heading of `CHANGELOG.md`. The validator checks it.
- **Names**: the skill folder, its `name`, the plugin and the marketplace entry are all called `agent-ready-repo`.
- **Description**: 1,024 characters at most. It keeps trigger phrases in English and in French, since it is the only text the agent reads to decide whether to load the skill.
- **Length**: every word of `SKILL.md` is read at every use. The validator caps it at 1,600 words. Detail goes in `references/` or `assets/`, which the agent reads only when needed.
- **Links**: every relative link must point to an existing file. Templates in `assets/` are excluded, because their links target the team's repository.
- **Compatibility**: installation and usage instructions stay tool-neutral. Claude Code, claude.ai and Codex are examples, not limits.
- **History**: add a short note to `CHANGELOG.md` for any change in behavior or any non-obvious fix.
- **Checks**: before publishing, run `python3 scripts/validate.py` and `claude plugin validate .`.

## Writing style

Docs, prompts and validator messages are in English, in plain language. Identifiers, commands and paths stay as they are. The skill tells agents to write a team's files in that team's language.

- Lead with what matters most.
- Use common words and the active voice.
- Write short sentences and paragraphs.
- Keep one term for one thing.
- Write "must" for a requirement.
- Use headings, lists and tables when they help the reader.
- Remove repeated or unneeded words.
- Limit acronyms and explain technical terms.
- Avoid double negatives.
- Keep the full technical meaning.

## Changing the skill

- The YAML header must stay valid.
- The text below the header is the product: an agent must read and apply every instruction.
- Prefer one short, clear instruction to one more exception or a repeated explanation.
- Every principle keeps its reason: the reason is what lets the agent apply it to a case nobody planned for.
