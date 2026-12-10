# AGENTS.md

<!--
Fill in the fields in square brackets and remove the sections that do not apply.
This file is read at every session: keep it short, detail goes in docs/.
Every rule says why, and names its safeguard when one exists.
-->

Entry point for AI agents and humans. This file **routes**; `docs/` holds the detail. Each piece of information has one place only: if it is missing here, follow "Read when…" at the bottom of the page.

## The project

[What the project is for, in two or three sentences. Where this repository stops and what lives elsewhere.]

| Folder | Role | Local rules |
| --- | --- | --- |
| `[folder]/` | [Role] | [`[folder]/AGENTS.md` or —] |

An `AGENTS.md` in a subfolder takes precedence over this one within that folder.

## Where the project stands

One source per question; when they disagree, it wins over the others.

| Question | Source |
| --- | --- |
| What is in production? | [Roadmap section, or releases page] |
| What are we working on, in what order? | [Roadmap or project board view] |
| Which version does this ticket target? | [Its milestone, not its title] |
| What are the details of a task? | [The ticket and its acceptance criterion] |
| Why this choice? | [`docs/adr/README.md`] |
| How was a version shipped? | [History or CHANGELOG] |

## Before starting a task

1. Place it in [the current priorities]. If it is not there, say so and ask before starting.
2. Do not rely on open tickets to know what is left: an open ticket may already be shipped. Cross-check with [the history] and report the gap.
3. Do not code anything that a decision still "Proposed" has yet to settle.
4. [Team-specific rule.]

At the end of a task, [the roadmap] says what changed.

## Commands

From `[folder]`:

| Action | Command |
| --- | --- |
| Install | [Command, with the lockfile frozen] |
| Run one test | [Targeted command] |
| All tests | [Command run by CI] |
| Lint, types, format | [Commands run by CI] |
| Build | [Command] |

## Definition of done

1. [If the team practices TDD] A test was written **before** the code and seen failing, then it passes.
2. All the commands above for the component touched pass, with no exception added to get there.
3. The relevant docs are up to date; a structural decision has its ADR.
4. [The roadmap or the ticket] says what the change moves forward.

## Non-negotiable rules

<!-- Format: rule, then why (reason or incident #NNN), then safeguard (linter, script, test) if one exists. -->

- **Secrets**: no secret in the repository, an image or a log. [Where they live and how to pass them to a command.]
- **Checks**: never loosen a linter, a test or an allowlist to let a change through: report it.
- **Dependencies**: every added dependency is listed in the PR (what, why, license).
- **Decisions**: nothing that contradicts an accepted ADR; to change course, a new ADR.
- **[Topic]**: [rule]. Why: [reason or incident]. Safeguard: [check or "none"].

## Reserved actions

| Action | Who decides | What the agent does |
| --- | --- | --- |
| Place or reorder a priority, a version | [Role] | Proposes |
| Accept an ADR | [Role] | Writes it with status "Proposed" |
| Tag, release, deploy | [Role] | Does not do it |
| Change CI, branch protection | [Role] | Proposes |

## Language and commits

[Language of docs, comments, commits and PRs; language of identifiers and error messages; commit convention.]

## Read when…

| You are about to… | Read |
| --- | --- |
| understand the architecture | [`docs/architecture.md`] |
| write or fix a test | [`docs/testing.md`] |
| set up the environment, run locally | [`docs/development.md`] |
| open a PR | [`docs/conventions.md`] |
| prepare a release | [`docs/release.md`] |
| make or challenge a decision | [`docs/adr/README.md`] |

When an agent repeats a mistake, we add a rule: a linter or a CI check first, or failing that a line in the relevant file.
