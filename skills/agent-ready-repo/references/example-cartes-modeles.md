# Real-world example: Infoclimat's `cartes-modeles` repository

This skill comes from the method used on `cartes-modeles`, the repository behind Infoclimat's weather model forecast maps: a Rust backend, a React frontend, an API and an MCP server, about 70 ADRs and more than 1,200 commits, mostly written with agents. The excerpts below come from its files, shortened and translated from French. They show a result, not a format to copy: each team writes its own.

## An entry point that routes

> Entry point for AI agents and humans. This file **routes**; `docs/` holds the detail. Each piece of information has one place only: if it is missing here, follow the index at the bottom of the page.

> One source per question; when they disagree, it wins over the others.
>
> | Question | Source |
> | --- | --- |
> | What is in production? | `docs/roadmap.md`, "In production today" |
> | What are we working on, in what order? | `docs/roadmap.md`, "Now" then "Next" |
> | Which version does this ticket target? | its GitHub milestone, not its title |
> | Why this choice? | the ADR, according to its status in `docs/adr/README.md` |
> | How was a version shipped? | `docs/historique.md` |

Each component has its own `AGENTS.md`, which "takes precedence over this one within its folder". At the bottom of the root file, a "Read when…" table points to about fifteen documents (`architecture.md`, `testing.md`, `release.md`…). The agent loads only what its task needs.

## The habit before starting

> 1. Place it in "Now" or "Still open" in the roadmap. If it is not there, say so and ask before starting.
> 2. Do not rely on the list of open tickets to know what is left: an open ticket may already be shipped. Cross-check with the roadmap and the history, and report the gap.
> 3. Do not place, reorder or renumber a version: that is the maintainer's decision.
> 4. Do not code anything that a "Proposed" ADR has yet to settle.
>
> At the end of a task, the roadmap says what changed.

This is what you would tell a new colleague on their first day.

## Reserved actions

> **Releases**: an agent does not create or push tags, does not publish images, does not change protection rules. Releasing is a human action.

> Placing, reordering or renumbering a version is a **maintainer decision**, dated here. An agent proposes it; it does not make it.

## Rules that say why

> **Never a named volume specific to one task**: nothing removes them, and the Mac's disk filled up three times (#890).

> **Units**: every added or changed parameter has its unit **checked** at the source, with the URL or table cited in the PR. […] Do not repeat: reflectivity is in dBZ, not mm/h. Safeguard: `model::tests::every_published_unit_is_one_of_the_closed_list`.

Each rule gives its reason, often the incident it came from. When possible, it names the check that enforces it.

## Tools rather than text

> What the compiler, the linters or CI can enforce, they enforce; the docs explain why.

> Never loosen a linter, an allowlist or the package age policy to let a change through: report it.

Examples in the repository: one script checks that the ADR index is up to date (`--write` regenerates it, CI fails otherwise); another enforces the dependency rule between crates; a third checks that images are pinned by digest.

## The improvement loop

> When an agent repeats a mistake, we add a rule: a linter or a CI check first, or failing that a line in the relevant file.

It is the last line of the file, and the most important one: the method learns from every mistake.

## A definition of done that can be checked

> 1. A test was written **before** the code and seen failing, then it passes.
> 3. All the commands above for the component touched pass, with no exception added to get there.
> 7. The glossary and the relevant docs are up to date; a structural decision has its ADR, and the issue that plans its work if it creates any.
> 8. The roadmap says what the change moves forward.

A dedicated agent role, `gardien-regles` ("rules keeper"), reviews a change against this list before the PR. It is read-only and returns the list of failures with their evidence.

## One text for every tool

The `CLAUDE.md` in each folder contains a single line, `@AGENTS.md`. The project's skills live in `.agents/skills/`, read by every agent, with symbolic links in `.claude/skills/` for Claude Code. Third-party skills are pinned and never edited; in case of conflict, the repository wins.

## The decision, the ticket and the roadmap

The ADR index restates the rules:

> An "Accepted" ADR is binding: nothing is coded that contradicts it. To change course, write a new ADR, which moves the old one to "Superseded by". A "Proposed" ADR is a draft: the maintainer settles it before the first line of code.
>
> **Tracking**: an ADR that creates work names the issue or epic that plans it; that issue carries the milestone, and so the target version. An ADR with no work says so: `none — <reason>`.

The roadmap keeps "In production today", "Now", "Next", "Still open" and "Later". When a version goes to production, its section moves as is to `historique.md` (the history), and whatever is still open moves up to "Still open".
