# Exemple réel — le dépôt `cartes-modeles` d'Infoclimat

Cette skill est tirée de la méthode appliquée sur `cartes-modeles`, le dépôt des cartes de prévision des modèles météo d'Infoclimat : un backend Rust, un frontend React, une API et un serveur MCP, environ 70 ADR et plus de 1 200 commits faits en grande partie avec des agents. Les extraits ci-dessous viennent de ses fichiers, raccourcis. Ils montrent un résultat, pas un format à recopier : chaque équipe écrit le sien.

## Un point d'entrée qui route

> Point d'entrée des agents IA et des humains. Ce fichier **route** ; `docs/` détaille. Chaque information n'a qu'un emplacement : si elle manque ici, suivre l'index en bas de page.

> Une source par question ; en cas de désaccord, elle prime sur les autres.
>
> | Question | Source |
> | --- | --- |
> | Qu'est-ce qui est en production ? | `docs/roadmap.md`, « En production aujourd'hui » |
> | Sur quoi travaille-t-on, dans quel ordre ? | `docs/roadmap.md`, « Maintenant » puis « Ensuite » |
> | Quelle version vise ce ticket ? | son jalon GitHub, pas son titre |
> | Pourquoi ce choix ? | l'ADR, d'après son statut dans `docs/adr/README.md` |
> | Comment une version a-t-elle été livrée ? | `docs/historique.md` |

Chaque composant a son propre `AGENTS.md`, « prioritaire sur celui-ci dans son périmètre ». En bas du fichier racine, un tableau « À lire quand… » renvoie vers une quinzaine de documents (`architecture.md`, `testing.md`, `release.md`…). L'agent ne charge que ce dont sa tâche a besoin.

## Le réflexe avant de commencer

> 1. La situer dans « Maintenant » ou « Restes ouverts » de la feuille de route. Si elle n'y est pas, le dire et demander avant de s'y lancer.
> 2. Ne pas se fier à la liste des tickets ouverts pour savoir ce qui reste : un ticket ouvert peut être déjà livré. Croiser avec la feuille de route et l'historique, et signaler l'écart.
> 3. Ne pas placer, réordonner ni renuméroter une version : c'est une décision du mainteneur.
> 4. Ne rien coder qu'un ADR « Proposé » doit encore trancher.
>
> En fin de tâche, la feuille de route dit ce qui a changé.

C'est ce qu'on dirait à un nouveau collègue le premier jour.

## Les gestes réservés

> **Publication** : un agent ne crée ni ne pousse de tag, ne publie pas d'image, ne modifie pas les règles de protection. La publication est un geste humain.

> Placer, réordonner ou renuméroter une version est une **décision du mainteneur**, datée ici. Un agent la propose, il ne la prend pas.

## Des règles qui disent pourquoi

> **Jamais de volume nommé propre à une tâche** : rien ne les supprime et le disque du Mac s'est rempli trois fois (#890).

> **Unités** : tout paramètre ajouté ou modifié a son unité **vérifiée** à la source, l'URL ou la table citée dans la PR. […] À ne pas reproduire : une réflectivité est en dBZ, pas en mm/h. Garde-fou : `model::tests::every_published_unit_is_one_of_the_closed_list`.

Chaque règle donne sa raison, et souvent l'incident d'où elle vient. Quand c'est possible, elle nomme le contrôle qui l'impose.

## Outiller plutôt qu'écrire

> Ce qui peut être imposé par le compilateur, les lints ou la CI l'est ; la doc explique pourquoi.

> Ne jamais assouplir un lint, une liste blanche ou la politique d'ancienneté des paquets pour faire passer un changement : le signaler.

Exemples dans le dépôt : un script vérifie que l'index des ADR est à jour (`--write` le régénère, la CI échoue sinon) ; un autre impose la règle de dépendance entre crates ; un troisième vérifie que les images sont épinglées par digest.

## La boucle d'amélioration

> Quand un agent répète une erreur, on ajoute une règle : d'abord un lint ou un contrôle CI, à défaut une ligne dans le fichier concerné.

C'est la dernière ligne du fichier, et la plus importante : la méthode apprend de chaque erreur.

## Une définition de « terminé » vérifiable

> 1. Un test a été écrit **avant** le code et vu en échec, puis il passe.
> 3. Toutes les commandes ci-dessus du composant touché sont vertes, sans dérogation ajoutée pour y parvenir.
> 7. Le glossaire et la doc concernée sont à jour ; une décision structurante a son ADR, et l'issue qui planifie son travail s'il en entraîne.
> 8. La feuille de route dit ce que le changement fait avancer.

Un rôle d'agent dédié, `gardien-regles`, relit un changement contre cette liste avant la PR. Il est en lecture seule et rend la liste des manquements avec leurs preuves.

## Un seul texte pour tous les outils

Le `CLAUDE.md` de chaque dossier contient une seule ligne, `@AGENTS.md`. Les skills du projet sont dans `.agents/skills/`, lues par tous les agents, avec des liens dans `.claude/skills/` pour Claude Code. Les skills tierces sont épinglées et ne s'éditent pas ; en cas de conflit, le dépôt prime.

## La décision, le ticket et la feuille de route

L'index des ADR rappelle les règles :

> Un ADR « Accepté » fait foi : on ne code rien qui le contredise. Pour changer d'avis, un nouvel ADR, qui fait passer l'ancien à « Remplacé par ». Un ADR « Proposé » est un brouillon : on le fait trancher par le mainteneur avant le premier code.
>
> **Suivi** : un ADR qui entraîne du travail nomme l'issue ou l'epic qui le planifie ; c'est elle qui porte le jalon, donc la version visée. Un ADR sans travail le dit : `aucun — <raison>`.

La feuille de route garde « En production aujourd'hui », « Maintenant », « Ensuite », « Restes ouverts » et « Plus tard ». Quand une version part en production, sa section part telle quelle dans `historique.md`, et ce qui reste ouvert remonte dans « Restes ouverts ».
