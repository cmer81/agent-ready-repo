# Agent-ready repo

An AI agent that nobody has told how the team works does whatever seems right to it, just like a newcomer. This skill helps a team **write its way of working down in the repository**, so the agent works like a member of the team. It knows what to do and in what order, where the truth lives, what it is not allowed to decide, and how to prove a task is done.

The method comes from the `cartes-modeles` repository at [Infoclimat](https://www.infoclimat.fr), which was largely built with agents. [Real excerpts](skills/agent-ready-repo/references/example-cartes-modeles.md) show what it looks like in production.

## The method in brief

1. Everything that matters is written in the repository: the agent arrives every morning with no memory.
2. One source per question, and it wins. `AGENTS.md` routes; `docs/` holds the detail.
3. The roadmap says what to work on; for anything else, ask first.
4. A lasting decision gets an ADR. An accepted ADR is binding; to change course, write a new one.
5. A result is proven: a test seen failing before the change, then passing after.
6. Irreversible actions (priorities, versions, releases) stay with humans: the agent proposes.
7. Every rule says why, ideally with the incident that created it.
8. What a tool can enforce (linter, script, CI), a tool enforces.
9. A repeated mistake becomes a rule. That is how the method improves.

The details and the workflow are in [the skill](skills/agent-ready-repo/SKILL.md).

## Install

### Claude Code, as a plugin

In a Claude Code session:

```text
/plugin install agent-ready-repo --marketplace cmer81/agent-ready-repo
```

Before Claude Code 2.1.275, or from a terminal:

```sh
claude plugin marketplace add cmer81/agent-ready-repo
claude plugin install agent-ready-repo@agent-ready-repo
```

The plugin is installed for you only. Add `--scope project` to turn it on for everyone working on the repository. The skill is then called `/agent-ready-repo:agent-ready-repo`, and Claude also loads it on its own when a request fits.

### Claude Code, by copying

From the root of the target project:

```sh
git clone https://github.com/cmer81/agent-ready-repo.git ../agent-ready-repo
mkdir -p .claude/skills
cp -R ../agent-ready-repo/skills/agent-ready-repo .claude/skills/
```

Committed in `.claude/skills/`, it serves the whole team; in `~/.claude/skills/`, only you, across all your projects. It is called `/agent-ready-repo`.

If the repository also serves other agents, keep a single copy in `.agents/skills/` and add a link for Claude Code:

```sh
mkdir -p .agents/skills .claude/skills
cp -R ../agent-ready-repo/skills/agent-ready-repo .agents/skills/
ln -s ../../.agents/skills/agent-ready-repo .claude/skills/agent-ready-repo
```

### Claude on the web and in the app

```sh
cd agent-ready-repo/skills && zip -r agent-ready-repo.zip agent-ready-repo
```

In Claude, open **Customize → Skills**, click **+**, then **Create skill → Upload a skill**, and choose the ZIP. Code execution must be turned on (**Settings → Capabilities**). In a Team or Enterprise organization, an admin allows it. The skill stays private to your account.

Without access to the repository, Claude is mostly useful there for running the interview with the team and drafting the files. To review a repository, use Claude Code.

### Codex

From the root of the target project:

```sh
git clone https://github.com/cmer81/agent-ready-repo.git ../agent-ready-repo
mkdir -p .agents/skills
cp -R ../agent-ready-repo/skills/agent-ready-repo .agents/skills/
```

The skill is called `$agent-ready-repo`.

### Other agents

Copy the whole `skills/agent-ready-repo` folder to the location your agent's documentation gives for the [Agent Skills](https://agentskills.io/specification) format. The templates and examples must stay next to `SKILL.md`. If the folder already exists, compare its contents before replacing it.

## Try it

Start with a review that changes nothing, on a ticket you already know:

> Use the agent-ready-repo skill to review this repository starting from issue #42. Tell me where you found the priority, the local rules, the test command and what the PR must contain. Propose useful additions without changing the repository.

Then have it write down what is written nowhere:

> With the agent-ready-repo skill, ask me the interview questions to write down our method: who decides what, what an agent must never do, and the incidents that taught us something.

Replace `#42` with a ticket from your project. If the agent hesitates between two sources that contradict each other, ask it to cite both. The team then states in `AGENTS.md` which one wins.

The skill works in any language: the agent writes the files in the team's language.

## Contents

- [The skill](skills/agent-ready-repo/SKILL.md): the principles, the workflow (review, gather, report, set up, test) and the limits.
- Templates:
  - [AGENTS.md](skills/agent-ready-repo/assets/AGENTS.template.md)
  - [an ADR](skills/agent-ready-repo/assets/adr.md) and [the ADR index](skills/agent-ready-repo/assets/adr-readme.md)
  - [the roadmap](skills/agent-ready-repo/assets/roadmap.md)
  - [the PR description](skills/agent-ready-repo/assets/pull-request.md)
  - [a reviewer role for Claude Code](skills/agent-ready-repo/assets/rules-keeper.md)
- [The interview](skills/agent-ready-repo/references/interview.md): the questions that get the method out of people's heads.
- Two examples: [real excerpts from cartes-modeles](skills/agent-ready-repo/references/example-cartes-modeles.md) and [a fictional walkthrough](skills/agent-ready-repo/references/example-walkthrough.md) that follows a decision all the way to the release.

A team that already tracks its priorities on a project board (GitHub Projects, Linear, Jira) does not need a roadmap file. It points to that view from `AGENTS.md`.

[MIT License](LICENSE)
