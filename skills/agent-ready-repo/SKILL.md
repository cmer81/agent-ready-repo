---
name: agent-ready-repo
description: Passes a team's way of working on to an AI agent so that it behaves like a member of the team. Covers AGENTS.md and CLAUDE.md, ADRs, a roadmap, a definition of done, evidence in pull requests, rules, and the actions reserved for humans. Use when making a repo agent-ready, onboarding an AI agent onto a team's workflow, writing or reviewing AGENTS.md or CLAUDE.md, setting up ADRs or a PR template, or checking that an agent can pick up a ticket on its own. Also use for requests in French such as « rendre un dépôt agent-ready », « écrire un AGENTS.md » or « faire travailler l'IA comme l'équipe ».
---

# Make an AI agent a member of the team

An agent that nobody has told how the team works does whatever seems right to it, just as a newcomer would. This skill helps write the team's method down in the repository, where people and agents both find it, and then checks that it is enough to pick up a ticket.

Think of the agent as a capable colleague who arrives every morning **with no memory**. It knows only what is written in the repository. When it hits a gap, it does not stop to ask: it fills the gap with something plausible. And it applies what it reads to the letter. The principles below follow from this.

## The principles of the method

Each principle comes with its reason. The reason is what lets the agent apply it to a case nobody planned for.

1. **Everything that matters is written in the repository.** What stays in meetings or chat threads does not exist for the agent.
2. **One source per question, and it wins.** `AGENTS.md` points to the sources; `docs/` holds the detail. Two sources that say the same thing end up disagreeing, and the agent picks one at random.
3. **The roadmap says what to work on; for anything else, ask first.** An eager agent grabs the first open ticket, which is often already shipped or not a priority.
4. **A lasting decision gets an ADR.** An accepted ADR is binding; a proposed ADR is not coded; to change course, write a new ADR. Without the context of a choice, the agent "fixes" what was deliberate.
5. **A result is proven.** A test seen failing before the change, then passing after; checks that were not run are reported. Saying "it works" without evidence is the most common agent failure.
6. **Irreversible actions stay with humans.** Priorities, versions, releases, branch protection, secrets: the agent proposes, it does not decide. A newcomer has role limits too.
7. **Every rule says why**, ideally with the incident that created it ("the disk filled up three times, #890"). A rule without a reason gets applied word for word, or worked around.
8. **What a tool can enforce, a tool enforces**: compiler, linter, script, CI. The docs explain why. A check is never loosened to let a change through: report the problem instead. People and agents forget text; a check does not forget.
9. **A repeated mistake becomes a rule**: a check first, or failing that a line in the relevant file. This loop is what turns the method into shared team knowledge that keeps improving.

[The real-world example](references/example-cartes-modeles.md) shows these principles at work in a production repository.

## Workflow

### 1. Review what exists

- Read the instructions at the root and in subfolders: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md`, `CONTRIBUTING.md`, `README.md`. Note duplicates and contradictions between files.
- Find where priorities, task details, decisions and release history live: project board, milestones, roadmap, ADRs, `CHANGELOG`, releases.
- List the commands that actually run, starting with CI: `.github/workflows/`, `Makefile`, `justfile`, `package.json` scripts, `pyproject.toml`, `Cargo.toml`, `.pre-commit-config.yaml`, `mise.toml`.
- List the permission boundaries: `CODEOWNERS`, branch protection, release workflow.

Use only the sources you can access, and change nothing at this stage.

### 2. Gather what is not written down

A team's method cannot be read from the code. Ask the team the questions in [the interview](references/interview.md), starting with: who decides what, which actions cannot be undone, which incidents have already happened, which mistakes keep coming back. Never invent an answer: write "to be decided" with the question that was asked.

### 3. Report the findings

For a review, return this table without changing any file:

| Question | Source found (path or link) | Status | Proposal |
| --- | --- | --- | --- |
| Which work has priority? | … | ok, missing, contradictory or not found | … |

Follow it with two lists: the **decisions the team must make**, then the **proposed additions**, most useful first.

### 4. Set it up

When the setup is requested, update the files you are allowed to change and keep the team's conventions. Link to an existing source rather than copying it. Write in the team's language: translate the templates when the team does not work in English.

| File | Role | Template |
| --- | --- | --- |
| `AGENTS.md` at the root | Entry point: routes to the sources, rules, commands, definition of done | [AGENTS.md](assets/AGENTS.template.md) |
| `<folder>/AGENTS.md` | Local rules for one component; wins within its folder | the same, shorter |
| `CLAUDE.md` next to each `AGENTS.md` | Makes Claude Code read `AGENTS.md`, without a copy | one line: `@AGENTS.md` |
| `docs/adr/NNNN-title.md` | One lasting decision | [ADR](assets/adr.md) |
| `docs/adr/README.md` | ADR rules and index | [ADR index](assets/adr-readme.md) |
| `docs/roadmap.md` | Priorities and releases, if no project board already is the source | [roadmap](assets/roadmap.md) |
| `.github/pull_request_template.md` | Links the request, the change and the evidence | [PR](assets/pull-request.md) |
| `.claude/agents/rules-keeper.md` | Reviews a change against the definition of done, for Claude Code | [rules keeper](assets/rules-keeper.md) |

- One text for every agent: `AGENTS.md` is the source, and tool-specific files (`CLAUDE.md`, Cursor rules, Copilot instructions) point to it without copying anything. Claude Code reads `AGENTS.md` directly only when no `CLAUDE.md` exists; a `CLAUDE.md` that contains only `@AGENTS.md` works in every case. If an existing `CLAUDE.md` holds rules, move them to `AGENTS.md`, then cut it down to the import.
- Keep `AGENTS.md` short: it is read at every session. Detail goes in `docs/`, behind a "Read when…" table.
- Propose a safeguard for every rule that a tool can enforce (linter, script, test, an index generated and checked by CI). Write it only when asked.

[The walkthrough](references/example-walkthrough.md) shows how an ADR, a ticket, a PR and the roadmap answer each other.

### 5. Test on a real ticket

Take a ticket the team knows well and work through it as a newcomer would. Find:

- the request and its acceptance criterion;
- its priority and target version;
- the rules for the component it touches and the decisions that apply;
- the command to run one targeted test, then the whole suite;
- the evidence the PR needs;
- who approves and who releases.

Report what cannot be found or contradicts something else. This is the real measure: a colleague who joins tomorrow must be able to follow the same path.

## Limits

- Do not change tickets, milestones, CI, branch protection or releases without an explicit request: propose the change.
- Do not invent a rule, a command or an owner: mark it "to be decided".
- When two sources contradict each other, cite both and let the team decide; the answer goes in `AGENTS.md`.
