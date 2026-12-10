---
name: agent-ready-repo
description: Transmet la méthode de travail d'une équipe à un agent IA pour qu'il se comporte comme un membre de l'équipe — AGENTS.md et CLAUDE.md, ADR, feuille de route, définition de « terminé », preuves dans les PR, règles et gestes réservés aux humains. À utiliser pour rendre un dépôt « agent-ready », écrire ou relire AGENTS.md / CLAUDE.md, mettre en place des ADR ou un modèle de PR, ou vérifier qu'un agent peut reprendre un ticket seul. Use when making a repo agent-ready, onboarding an AI agent onto a team's workflow, or writing AGENTS.md, CLAUDE.md, ADRs, a definition of done or a PR template.
---

# Faire d'un agent IA un membre de l'équipe

Un agent à qui l'on n'a pas expliqué les façons de faire de l'équipe fait comme bon lui semble, comme le ferait un nouveau venu. Cette skill aide à écrire la méthode de l'équipe dans le dépôt, là où humains et agents la retrouvent, puis à vérifier qu'elle suffit pour reprendre un ticket.

Se représenter l'agent comme un collègue compétent qui arrive chaque matin **sans mémoire**. Il ne sait que ce qui est écrit dans le dépôt. Face à un trou, il ne s'arrête pas pour demander : il comble avec quelque chose de plausible. Et il applique ce qu'il lit à la lettre. Les principes ci-dessous en découlent.

## Les principes de la méthode

Chaque principe vient avec sa raison : c'est elle qui permet de l'appliquer dans un cas imprévu.

1. **Tout ce qui compte est écrit dans le dépôt.** Ce qui reste à l'oral ou dans une messagerie n'existe pas pour l'agent.
2. **Une source par question, et elle prime.** `AGENTS.md` route vers les sources ; `docs/` détaille. Deux sources qui disent la même chose finissent par diverger, et l'agent choisira l'une au hasard.
3. **La feuille de route dit quoi faire ; hors d'elle, on demande.** Un agent volontaire attaque le premier ticket ouvert, souvent déjà livré ou pas prioritaire.
4. **Une décision durable a son ADR.** Un ADR accepté fait foi ; un ADR proposé ne se code pas ; pour changer d'avis, on écrit un nouvel ADR. Sans le contexte d'un choix, l'agent « corrige » ce qui était délibéré.
5. **Un résultat se prouve.** Un test vu en échec avant le changement, puis vert après ; les contrôles non exécutés sont signalés. Déclarer « ça marche » sans preuve est l'échec le plus courant d'un agent.
6. **Les gestes irréversibles restent humains.** Priorités, versions, publication, protections, secrets : l'agent propose, il ne décide pas. Un nouveau venu a lui aussi des limites de rôle.
7. **Chaque règle dit pourquoi**, idéalement avec l'incident qui l'a fait naître (« le disque s'est rempli trois fois, #890 »). Une règle sans raison est appliquée au mot près, ou contournée.
8. **Ce qui peut être imposé par un outil l'est** : compilateur, lint, script, CI. La doc explique pourquoi. On n'assouplit jamais un contrôle pour faire passer un changement : on le signale. Un texte s'oublie, humain comme agent ; un contrôle, non.
9. **Une erreur répétée devient une règle** : d'abord un contrôle, à défaut une ligne dans le fichier concerné. C'est cette boucle qui transforme la méthode en intelligence commune qui s'améliore.

[L'exemple réel](references/exemple-cartes-modeles.md) montre ces principes en place dans un dépôt de production.

## Déroulé

### 1. Examiner l'existant

- Lire les instructions à la racine et dans les dossiers : `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md`, `CONTRIBUTING.md`, `README.md`. Noter les doublons et les contradictions entre fichiers.
- Repérer où vivent la priorité, le détail des tâches, les décisions et l'historique des livraisons : tableau de projet, jalons, feuille de route, ADR, `CHANGELOG`, releases.
- Relever les commandes réellement exécutées, en priorité celles de la CI : `.github/workflows/`, `Makefile`, `justfile`, scripts de `package.json`, `pyproject.toml`, `Cargo.toml`, `.pre-commit-config.yaml`, `mise.toml`.
- Relever les limites d'autorisation : `CODEOWNERS`, protections de branche, workflow de publication.

Utiliser uniquement les sources accessibles et ne rien modifier à ce stade.

### 2. Recueillir ce qui n'est pas écrit

La méthode d'une équipe ne se déduit pas du code. Poser à l'équipe les questions de [l'entretien](references/entretien.md), en commençant par : qui décide quoi, quels gestes sont irréversibles, quels incidents ont déjà eu lieu, quelles erreurs reviennent. Ne jamais inventer une réponse : écrire « à trancher » avec la question posée.

### 3. Rendre le constat

Pour un examen, rendre ce tableau sans modifier aucun fichier :

| Question | Source trouvée (chemin ou lien) | État | Proposition |
| --- | --- | --- | --- |
| Quel travail est prioritaire ? | … | ok, manquant, contradictoire ou introuvable | … |

Le suivre de deux listes : les **décisions à faire trancher** par l'équipe, puis les **ajouts proposés**, du plus utile au moins utile.

### 4. Mettre en place

Quand la mise en place est demandée, mettre à jour les fichiers autorisés en gardant les conventions de l'équipe. Relier une source existante plutôt que la recopier.

| Fichier | Rôle | Modèle |
| --- | --- | --- |
| `AGENTS.md` à la racine | Point d'entrée : route vers les sources, règles, commandes, « terminé » | [AGENTS.md](assets/modele-AGENTS.md) |
| `<dossier>/AGENTS.md` | Règles locales d'un composant ; prime dans son périmètre | le même, réduit |
| `CLAUDE.md` à côté de chaque `AGENTS.md` | Fait lire `AGENTS.md` à Claude Code, sans copie | une seule ligne : `@AGENTS.md` |
| `docs/adr/NNNN-titre.md` | Une décision durable | [ADR](assets/adr.md) |
| `docs/adr/README.md` | Règles et index des ADR | [index des ADR](assets/adr-readme.md) |
| `docs/roadmap.md` | Priorités et livraisons, si aucun tableau de projet ne fait déjà foi | [feuille de route](assets/roadmap.md) |
| `.github/pull_request_template.md` | Relie demande, changement et preuves | [PR](assets/pull-request.md) |
| `.claude/agents/gardien-regles.md` | Relecteur de la définition de « terminé », pour Claude Code | [gardien](assets/gardien-regles.md) |

- Un seul texte pour tous les agents : `AGENTS.md` fait foi, les fichiers propres à un outil (`CLAUDE.md`, règles Cursor, instructions Copilot) y renvoient sans rien recopier. Claude Code ne lit `AGENTS.md` directement que si aucun `CLAUDE.md` n'existe ; un `CLAUDE.md` réduit à `@AGENTS.md` fonctionne dans tous les cas. Un `CLAUDE.md` existant qui contient des règles : les déplacer dans `AGENTS.md`, puis le réduire à l'import.
- Garder `AGENTS.md` court : il est relu à chaque session. Le détail va dans `docs/`, derrière un tableau « À lire quand… ».
- Proposer un garde-fou pour chaque règle qui peut être outillée (lint, script, test, index généré et vérifié par la CI). L'écrire seulement si c'est demandé.

[L'exemple fil rouge](references/exemple-fil-rouge.md) montre comment un ADR, un ticket, une PR et la feuille de route se répondent.

### 5. Vérifier sur un ticket réel

Prendre un ticket que l'équipe connaît et le parcourir comme un nouveau venu. Retrouver :

- la demande et son critère d'acceptation ;
- sa priorité et la version visée ;
- les règles du composant touché et les décisions qui s'appliquent ;
- la commande pour lancer un test ciblé, puis toute la suite ;
- les preuves à joindre à la PR ;
- qui valide et qui publie.

Signaler ce qui est introuvable ou contradictoire. C'est la vraie mesure : un collègue qui arrive demain doit pouvoir faire le même parcours.

## Limites

- Ne modifier ni ticket, ni jalon, ni CI, ni protection de branche, ni publication sans demande explicite : proposer le changement.
- Ne pas inventer de règle, de commande ou de responsable : marquer « à trancher ».
- Quand deux sources se contredisent, citer les deux et faire trancher l'équipe ; la réponse va dans `AGENTS.md`.
