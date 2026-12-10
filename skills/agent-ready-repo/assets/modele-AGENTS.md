# AGENTS.md

<!--
Adapter les champs entre crochets et retirer les sections qui ne s'appliquent pas.
Ce fichier est relu à chaque session : le garder court, le détail va dans docs/.
Chaque règle dit pourquoi, et nomme son garde-fou quand il existe.
-->

Point d'entrée des agents IA et des humains. Ce fichier **route** ; `docs/` détaille. Chaque information n'a qu'un emplacement : si elle manque ici, suivre « À lire quand… » en bas de page.

## Le projet

[Finalité du projet en deux ou trois phrases. Où s'arrête ce dépôt et ce qui vit ailleurs.]

| Dossier | Rôle | Règles locales |
| --- | --- | --- |
| `[dossier]/` | [Rôle] | [`[dossier]/AGENTS.md` ou —] |

Un `AGENTS.md` de sous-dossier est prioritaire sur celui-ci dans son périmètre.

## Où en est le projet

Une source par question ; en cas de désaccord, elle prime sur les autres.

| Question | Source |
| --- | --- |
| Qu'est-ce qui est en production ? | [Feuille de route, section, ou page de releases] |
| Sur quoi travaille-t-on, dans quel ordre ? | [Feuille de route ou vue du tableau de projet] |
| Quelle version vise ce ticket ? | [Son jalon, pas son titre] |
| Quel est le détail d'un travail ? | [Le ticket et son critère d'acceptation] |
| Pourquoi ce choix ? | [`docs/adr/README.md`] |
| Comment une version a-t-elle été livrée ? | [Historique ou CHANGELOG] |

## Avant de commencer une tâche

1. La situer dans [la priorité courante]. Si elle n'y est pas, le dire et demander avant de s'y lancer.
2. Ne pas se fier aux tickets ouverts pour savoir ce qui reste : un ticket ouvert peut être déjà livré. Croiser avec [l'historique] et signaler l'écart.
3. Ne rien coder qu'une décision encore « Proposée » doit trancher.
4. [Règle propre à l'équipe.]

En fin de tâche, [la feuille de route] dit ce qui a changé.

## Commandes

Depuis `[dossier]` :

| Action | Commande |
| --- | --- |
| Installer | [Commande, avec le lockfile figé] |
| Lancer un seul test | [Commande ciblée] |
| Tous les tests | [Commande lancée par la CI] |
| Lint, types, format | [Commandes lancées par la CI] |
| Build | [Commande] |

## Définition de « terminé »

1. [Si l'équipe pratique le TDD] Un test a été écrit **avant** le code et vu en échec, puis il passe.
2. Toutes les commandes ci-dessus du composant touché sont vertes, sans dérogation ajoutée pour y parvenir.
3. La doc concernée est à jour ; une décision structurante a son ADR.
4. [La feuille de route ou le ticket] dit ce que le changement fait avancer.

## Règles non négociables

<!-- Format : règle, puis pourquoi (raison ou incident #NNN), puis garde-fou (lint, script, test) s'il existe. -->

- **Secrets** : aucun secret dans le dépôt, une image ou un log. [Où ils vivent et comment les passer à une commande.]
- **Contrôles** : ne jamais assouplir un lint, un test ou une liste blanche pour faire passer un changement : le signaler.
- **Dépendances** : toute dépendance ajoutée est signalée dans la PR (quoi, pourquoi, licence).
- **Décisions** : rien de contraire à un ADR accepté ; pour changer d'avis, un nouvel ADR.
- **[Sujet]** : [règle]. Pourquoi : [raison ou incident]. Garde-fou : [contrôle ou « aucun »].

## Gestes réservés

| Geste | Qui décide | Ce que fait l'agent |
| --- | --- | --- |
| Placer ou réordonner une priorité, une version | [Rôle] | Propose |
| Accepter un ADR | [Rôle] | Rédige au statut « Proposé » |
| Taguer, publier, déployer | [Rôle] | Ne le fait pas |
| Modifier la CI, les protections de branche | [Rôle] | Propose |

## Langue et commits

[Langue des docs, commentaires, commits et PR ; langue des identifiants et messages d'erreur ; convention de commit.]

## À lire quand…

| Vous allez… | Lire |
| --- | --- |
| comprendre l'architecture | [`docs/architecture.md`] |
| écrire ou réparer un test | [`docs/testing.md`] |
| installer l'environnement, lancer en local | [`docs/development.md`] |
| ouvrir une PR | [`docs/conventions.md`] |
| préparer une version | [`docs/release.md`] |
| prendre ou remettre en cause une décision | [`docs/adr/README.md`] |

Quand un agent répète une erreur, on ajoute une règle : d'abord un lint ou un contrôle CI, à défaut une ligne dans le fichier concerné.
