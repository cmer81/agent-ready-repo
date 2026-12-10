# AGENTS.md

<!-- Adapter les champs entre crochets et retirer les sections qui ne s’appliquent pas. -->

## Projet et périmètre

[Finalité du projet et liste courte des composants.]
[Emplacements des règles locales et personnes qui décident des changements de périmètre ou des publications.]

## Où trouver l’information

| Question | Source de référence |
| --- | --- |
| Quel travail est prioritaire ? | [Vue du tableau de projet ou feuille de route] |
| Quel résultat attend-on ? | [Ticket et critères d’acceptation] |
| Pourquoi cette décision ? | [Index des ADR ou registre existant] |
| Qu’est-ce qui a été livré ? | [Historique des versions et preuves de vérification] |

## Vérifier un changement

| Action | Commande et dossier de lancement |
| --- | --- |
| Tester le composant | [Commande et prérequis] |
| Contrôler le style et les types | [Commandes utilisées par la CI] |

## Définition de « terminé »

- Le résultat répond aux critères du ticket.
- Les vérifications applicables sont consignées dans la PR, avec les limites restantes.
- [Si l’équipe pratique le TDD, ajouter la preuve du test vu en échec avant le changement, puis passé après.]
- [Préciser quand mettre à jour les docs et le suivi du projet.]
