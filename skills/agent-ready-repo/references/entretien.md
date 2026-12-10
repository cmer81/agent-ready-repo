# Entretien — faire parler la méthode de l'équipe

La méthode d'une équipe vit en grande partie dans les têtes. Ces questions servent à l'écrire. Les poser aux personnes qui font le travail, pas les deviner. Pour chaque réponse, noter **où l'écrire** et **si un outil peut l'imposer**.

## Rôles et décisions

- Qui décide de ce qui est prioritaire ? De l'ordre et du numéro des versions ?
- Qui tranche une décision d'architecture ? Qui relit et approuve une PR ?
- Qui publie, tague, déploie ? Un agent a-t-il le droit de le faire ?
- Qu'est-ce qu'un agent peut faire seul, et qu'est-ce qu'il doit proposer et faire valider ?

## Où vit la vérité

- Où voit-on ce qui est prioritaire maintenant ? Ce qui est en production ?
- Où est le détail d'une tâche et son critère d'acceptation ?
- Où retrouve-t-on pourquoi un choix a été fait ?
- Où trouve-t-on comment une version a été livrée et vérifiée ?
- Si deux de ces sources se contredisent, laquelle fait foi ?

## Façon de travailler

- Écrivez-vous le test avant le code ? Quel genre de test pour quel genre de code ?
- Quelles commandes doivent être vertes avant une PR ? Lesquelles la CI lance-t-elle ?
- Conventions de branche, de commit, de langue (docs, code, messages d'erreur) ?
- Quelle taille de PR, quel découpage ? Qu'attendez-vous dans sa description ?
- Quand une tâche est-elle « terminée » ? Quelle doc ou quel suivi faut-il mettre à jour ?

## Interdits et gestes irréversibles

- Qu'est-ce qui ne doit jamais arriver dans le dépôt (secrets, configuration d'environnement, fichiers générés…) ?
- Quelles dépendances, images ou licences sont acceptées ? Qui valide un ajout ?
- Quels contrôles ne doivent jamais être assouplis pour faire passer un changement ?
- Quelles parties sont sensibles (migrations, format publié, contrat d'API) et qu'exigent-elles en plus ?

## Mémoire des incidents

- Qu'est-ce qui a déjà cassé, et quelle règle en est sortie ?
- Quelle erreur un nouveau venu fait-il presque toujours ?
- Quelles erreurs les agents IA ont-ils déjà répétées sur ce dépôt ?
- Pour chacune : peut-on la rendre impossible par un lint, un script ou un test ? Sinon, dans quel fichier l'écrire ?

## Après l'entretien

Rendre la liste des réponses avec, pour chacune, le fichier où elle va et le garde-fou possible. Ce qui reste sans réponse est marqué « à trancher », avec la personne à qui le demander.
