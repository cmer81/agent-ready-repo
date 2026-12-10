# Interview: getting the team's method out of people's heads

Most of a team's method lives in people's heads. These questions help write it down. Ask them to the people who do the work; do not guess the answers. For each answer, note **where to write it** and **whether a tool can enforce it**.

## Roles and decisions

- Who decides what has priority? The order and numbering of versions?
- Who settles an architecture decision? Who reviews and approves a PR?
- Who releases, tags, deploys? Is an agent allowed to?
- What can an agent do on its own, and what must it propose and have approved?

## Where the truth lives

- Where do you see what has priority right now? What is in production?
- Where are the details of a task and its acceptance criterion?
- Where do you find why a choice was made?
- Where do you find how a version was shipped and checked?
- If two of these sources contradict each other, which one wins?

## Way of working

- Do you write the test before the code? What kind of test for what kind of code?
- Which commands must pass before a PR? Which ones does CI run?
- Conventions for branches, commits, language (docs, code, error messages)?
- What PR size, what split? What do you expect in its description?
- When is a task "done"? Which docs or tracking must be updated?

## Forbidden and irreversible actions

- What must never end up in the repository (secrets, environment configuration, generated files…)?
- Which dependencies, images or licenses are accepted? Who approves an addition?
- Which checks must never be loosened to let a change through?
- Which parts are sensitive (migrations, published formats, API contracts), and what extra do they require?

## Memory of incidents

- What has already broken, and which rule came out of it?
- Which mistake does a newcomer almost always make?
- Which mistakes have AI agents already repeated in this repository?
- For each one: can a linter, a script or a test make it impossible? If not, which file should it go in?

## After the interview

Return the list of answers with, for each one, the file it goes in and the possible safeguard. What remains unanswered is marked "to be decided", with the person to ask.
