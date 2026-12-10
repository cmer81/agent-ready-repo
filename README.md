# Agent-ready repo

Une skill pour rendre un dépôt plus facile à reprendre par un humain ou un agent IA. Elle aide à retrouver la tâche, les règles locales, les décisions et les vérifications attendues avant de modifier le code.

## Essayer avec Codex

Depuis la racine du projet cible, clonez ce dépôt à côté de votre projet et copiez le dossier complet de la skill. Les modèles et l’exemple doivent rester avec le fichier `SKILL.md`.

```sh
git clone https://github.com/cmer81/agent-ready-repo.git ../agent-ready-repo
mkdir -p .agents/skills
cp -R ../agent-ready-repo/skills/agent-ready-repo .agents/skills/
```

Si `.agents/skills/agent-ready-repo` existe déjà, comparez son contenu avec la nouvelle version avant de le remplacer. Pour un autre agent, utilisez l’emplacement indiqué par sa documentation sur le format [Agent Skills](https://agentskills.io/specification).

Dans Codex, essayez d’abord sur un ticket que vous connaissez déjà.

> Utilise $agent-ready-repo pour examiner ce dépôt à partir de l’issue #42. Indique où tu as trouvé la priorité, les règles locales, la commande de test et ce qu’on doit mettre dans la PR. Propose les ajouts utiles sans modifier le dépôt.

Remplacez `#42` par un ticket de votre projet. Si l’agent hésite entre deux sources contradictoires, demandez-lui de citer les deux. L’équipe peut ensuite indiquer laquelle fait foi dans `AGENTS.md`.

## Contenu

- [La skill](skills/agent-ready-repo/SKILL.md) explique comment adapter la méthode aux outils et aux règles du projet.
- Les quatre modèles couvrent [AGENTS.md](skills/agent-ready-repo/assets/AGENTS.md), [un ADR](skills/agent-ready-repo/assets/adr.md), [la feuille de route](skills/agent-ready-repo/assets/roadmap.md) et [la description d’une PR](skills/agent-ready-repo/assets/pull-request.md).
- [L’exemple fictif](skills/agent-ready-repo/references/exemple-fil-rouge.md) suit une décision, un ticket, un test, une livraison et une vérification encore ouverte.

Les modèles sont utilisables directement. Une équipe qui suit déjà ses priorités dans GitHub Projects peut pointer vers cette vue depuis `AGENTS.md`.

[Licence MIT](LICENSE)
