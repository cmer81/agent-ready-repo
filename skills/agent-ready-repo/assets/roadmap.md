# Feuille de route

<!--
À créer seulement si aucun tableau de projet ne fait déjà foi. Sinon, pointer vers sa vue depuis AGENTS.md.
-->

Ce que chaque version vise, dans quel ordre, et ce qui doit être vrai pour la publier. Le détail du travail est dans les tickets cités ; le pourquoi, dans les ADR ; ce qui est déjà livré, dans [l'historique].

**Tenir ce fichier** :

- Chaque version prévue est dans **Maintenant** (la prochaine), **Ensuite** (placée, pas commencée) ou **Plus tard** (sans numéro).
- Le jour où une version est en production, sa section part dans [l'historique], « En production » est mis à jour, et ce qui reste ouvert remonte dans « Restes ouverts ».
- La version visée par un ticket est son jalon, pas son titre.
- Placer, réordonner ou renuméroter une version est une décision de [rôle], datée ici. Un agent la propose, il ne la prend pas.

## En production

| Composant | Version et date | Ce que l'utilisateur a, et comment on l'a vérifié |
| --- | --- | --- |
| [Composant] | [Version, date] | [Résultat observable et vérification] |

## Maintenant

Une tâche qui ne relève ni de cette section ni des restes ouverts se demande à [rôle] avant de commencer.

| Résultat attendu | Ticket ou jalon | Décision nécessaire |
| --- | --- | --- |
| [Travail autorisé ou en cours] | [Lien] | [Décision en attente, si applicable] |

## Ensuite

| Version | Sujet | Condition pour démarrer |
| --- | --- | --- |
| [Version] | [Travail envisagé] | [Dépendance ou décision] |

## Restes ouverts

| Reste | Venu de | Ticket |
| --- | --- | --- |
| [Vérification incomplète ou travail restant] | [Version, ticket ou incident d'origine] | [Lien ou « sans ticket »] |

## Plus tard, sans version attribuée

- [Sujet] — [ticket]
