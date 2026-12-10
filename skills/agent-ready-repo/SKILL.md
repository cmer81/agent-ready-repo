---
name: agent-ready-repo
description: Examine ou adapte l’organisation d’un dépôt pour le travail avec des agents IA. À utiliser pour mettre en place ou relire AGENTS.md, les ADR, les sources de priorité et la traçabilité des tests et des pull requests.
---

# Organiser un dépôt pour les agents IA

L’objectif est qu’une personne ou un agent puisse reprendre un ticket et retrouver le travail attendu, les règles applicables, les décisions et la preuve du résultat.

## Examiner le dépôt cible

- Lire les instructions à la racine et dans le périmètre concerné. Repérer le rôle du README, des tickets, de la feuille de route ou du tableau de projet, des ADR, de la CI et de l’historique des versions. Utiliser uniquement les sources accessibles.
- Quand le demandeur fournit un ticket, vérifier son périmètre, sa priorité et son état à partir des sources désignées par le projet. Si un ticket ouvert semble déjà livré, citer l’écart et la preuve de livraison. Si aucune source ne permet de trancher une contradiction qui affecte le travail, demander à l’équipe de la résoudre.
- Repérer les commandes de vérification réellement exécutées par la CI ou documentées par le projet. Relever les limites d’autorisation, par exemple qui valide une décision d’architecture ou déclenche une publication.

## Adapter ce qui manque

Pour un examen, rendre les constats et les changements proposés. Pour une mise en place demandée, mettre à jour les fichiers autorisés en conservant les conventions de l’équipe. Garder une source de référence par question et ajouter un lien vers une source existante quand elle suffit.

- Utiliser le [modèle AGENTS.md](assets/AGENTS.md) comme point d’entrée pour le périmètre, les commandes, les règles locales et la définition de « terminé ».
- Utiliser le [modèle d’ADR](assets/adr.md) pour une décision durable qui mérite de conserver son contexte, ses alternatives et ses conséquences. Préserver son statut réel et relier le travail de suivi lorsque l’équipe l’a identifié.
- Utiliser le [modèle de feuille de route](assets/roadmap.md) si l’équipe a besoin d’une vue d’ensemble supplémentaire. Documenter les priorités, les livraisons vérifiées et les vérifications encore ouvertes dans le système choisi par l’équipe.
- Utiliser le [modèle de pull request](assets/pull-request.md) pour relier la demande, le changement et les preuves. Si le projet pratique le TDD, décrire l’échec attendu du test avant le correctif et le résultat après. Signaler les contrôles non exécutés et les résultats invérifiables.

Lire [l’exemple de bout en bout](references/exemple-fil-rouge.md) lorsqu’il faut illustrer le lien entre un ADR, un ticket, une PR et la feuille de route.

## Vérifier sur un ticket

Parcourir les liens et vérifier qu’un collègue peut retrouver la demande, les règles du composant, la commande de test et les preuves à joindre à la PR. Mentionner les informations introuvables ou les décisions à faire trancher. Toute modification d’un ticket, d’un jalon, d’une règle de CI ou d’un état de publication dépend de la demande réelle et des autorisations du projet.
