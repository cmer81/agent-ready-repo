# Agent-ready repo

Un agent IA à qui l'on n'explique pas les procédures de l'équipe fait comme bon lui semble, exactement comme un nouveau venu. Cette skill aide une équipe à **écrire sa méthode de travail dans le dépôt**, pour que l'agent travaille comme un membre de l'équipe. Il sait quoi faire et dans quel ordre, où se trouve la vérité, ce qu'il n'a pas le droit de décider et comment prouver qu'une tâche est finie.

La méthode vient du dépôt `cartes-modeles` d'[Infoclimat](https://www.infoclimat.fr), qui a été en grande partie développé avec des agents. [Des extraits réels](skills/agent-ready-repo/references/exemple-cartes-modeles.md) montrent ce qu'elle donne en production.

## La méthode en bref

1. Tout ce qui compte est écrit dans le dépôt : l'agent arrive chaque matin sans mémoire.
2. Une source par question, et elle prime. `AGENTS.md` route ; `docs/` détaille.
3. La feuille de route dit quoi faire ; hors d'elle, on demande.
4. Une décision durable a son ADR. Un ADR accepté fait foi ; pour changer d'avis, on en écrit un nouveau.
5. Un résultat se prouve : un test vu en échec avant le changement, puis vert après.
6. Les gestes irréversibles (priorités, versions, publication) restent humains : l'agent propose.
7. Chaque règle dit pourquoi, idéalement avec l'incident qui l'a fait naître.
8. Ce qui peut être imposé par un outil (lint, script, CI) l'est.
9. Une erreur répétée devient une règle. C'est ainsi que la méthode s'améliore.

Le détail et le déroulé sont dans [la skill](skills/agent-ready-repo/SKILL.md).

## Installer

### Claude Code, comme plugin

Dans une session Claude Code :

```text
/plugin install agent-ready-repo --marketplace cmer81/agent-ready-repo
```

Avant Claude Code 2.1.275, ou depuis un terminal :

```sh
claude plugin marketplace add cmer81/agent-ready-repo
claude plugin install agent-ready-repo@agent-ready-repo
```

Le plugin est installé pour vous seul. Ajoutez `--scope project` pour l'activer pour tous ceux qui travaillent sur le dépôt. La skill s'appelle alors `/agent-ready-repo:agent-ready-repo`, et Claude la charge aussi seul quand la demande s'y prête.

### Claude Code, par copie

Depuis la racine du projet cible :

```sh
git clone https://github.com/cmer81/agent-ready-repo.git ../agent-ready-repo
mkdir -p .claude/skills
cp -R ../agent-ready-repo/skills/agent-ready-repo .claude/skills/
```

Versionné dans `.claude/skills/`, elle sert à toute l'équipe ; dans `~/.claude/skills/`, à vous seul, sur tous vos projets. Elle s'appelle `/agent-ready-repo`.

Si le dépôt sert aussi à d'autres agents, gardez une seule copie dans `.agents/skills/` et faites un lien pour Claude Code :

```sh
mkdir -p .agents/skills .claude/skills
cp -R ../agent-ready-repo/skills/agent-ready-repo .agents/skills/
ln -s ../../.agents/skills/agent-ready-repo .claude/skills/agent-ready-repo
```

### Claude sur le web et dans l'application

```sh
cd agent-ready-repo/skills && zip -r agent-ready-repo.zip agent-ready-repo
```

Dans Claude, ouvrez **Customize → Skills**, cliquez **+**, puis **Create skill → Upload a skill**, et choisissez le ZIP. L'exécution de code doit être activée (**Settings → Capabilities**). Dans une organisation Team ou Enterprise, c'est un administrateur qui l'autorise. La skill reste privée à votre compte.

Sans accès au dépôt, Claude y sert surtout à mener l'entretien avec l'équipe et à rédiger les fichiers. Pour l'examen d'un dépôt, préférez Claude Code.

### Codex

Depuis la racine du projet cible :

```sh
git clone https://github.com/cmer81/agent-ready-repo.git ../agent-ready-repo
mkdir -p .agents/skills
cp -R ../agent-ready-repo/skills/agent-ready-repo .agents/skills/
```

La skill s'appelle `$agent-ready-repo`.

### Autres agents

Copiez le dossier complet `skills/agent-ready-repo` à l'emplacement indiqué par la documentation de l'agent pour le format [Agent Skills](https://agentskills.io/specification). Les modèles et les exemples doivent rester à côté de `SKILL.md`. Si le dossier existe déjà, comparez son contenu avant de le remplacer.

## Essayer

Commencez par un examen, sans rien modifier, sur un ticket que vous connaissez déjà :

> Utilise la skill agent-ready-repo pour examiner ce dépôt à partir de l'issue #42. Indique où tu as trouvé la priorité, les règles locales, la commande de test et ce qu'on doit mettre dans la PR. Propose les ajouts utiles sans modifier le dépôt.

Puis faites écrire ce qui n'est écrit nulle part :

> Avec la skill agent-ready-repo, pose-moi les questions de l'entretien pour écrire notre méthode : qui décide quoi, ce qu'un agent ne doit jamais faire, et les incidents qui nous ont appris quelque chose.

Remplacez `#42` par un ticket de votre projet. Si l'agent hésite entre deux sources qui se contredisent, demandez-lui de citer les deux. L'équipe indique ensuite dans `AGENTS.md` laquelle fait foi.

## Contenu

- [La skill](skills/agent-ready-repo/SKILL.md) : les principes, le déroulé (examiner, recueillir, constater, mettre en place, vérifier) et les limites.
- Les modèles :
  - [AGENTS.md](skills/agent-ready-repo/assets/modele-AGENTS.md)
  - [un ADR](skills/agent-ready-repo/assets/adr.md) et [l'index des ADR](skills/agent-ready-repo/assets/adr-readme.md)
  - [la feuille de route](skills/agent-ready-repo/assets/roadmap.md)
  - [la description d'une PR](skills/agent-ready-repo/assets/pull-request.md)
  - [un rôle de relecteur pour Claude Code](skills/agent-ready-repo/assets/gardien-regles.md)
- [L'entretien](skills/agent-ready-repo/references/entretien.md) : les questions qui font sortir la méthode des têtes.
- Deux exemples : [extraits réels de cartes-modeles](skills/agent-ready-repo/references/exemple-cartes-modeles.md) et [un fil rouge fictif](skills/agent-ready-repo/references/exemple-fil-rouge.md), qui suit une décision jusqu'à la livraison.

Une équipe qui suit déjà ses priorités dans un tableau de projet (GitHub Projects, Linear, Jira) n'a pas besoin de feuille de route en fichier. Elle pointe vers cette vue depuis `AGENTS.md`.

[Licence MIT](LICENSE)
