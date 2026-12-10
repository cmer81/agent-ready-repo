# Exemple fictif — Une file d’export pour un catalogue

## ADR 0007 — Déporter les exports volumineux

Statut — Accepté. Suivi — ticket fictif #42.

Les exports volumineux dépassent parfois le délai de réponse HTTP. L’équipe compare l’allongement du délai, qui garde les requêtes ouvertes, et une file de traitement, qui exige un statut consultable. Elle retient la file pour les exports volumineux. La réponse donne un identifiant d’export et le client peut consulter son état.

## Ticket #42 — Rendre le statut consultable

Le ticket entre dans le jalon fictif 0.8.0. Son critère d’acceptation est observable. Une demande d’export volumineux répond avec un identifiant, puis le statut permet de constater que le fichier est prêt. L’ADR motive le choix et le ticket précise le comportement attendu.

## PR #51 — Vérifier avant et après

Le test de contrat demande un export volumineux et vérifie que la réponse contient l’identifiant. Avant le changement, il échoue parce que la réponse lance un téléchargement direct. Après le changement, ce même test passe. Un test d’intégration vérifie ensuite le passage de l’état « en attente » à « prêt ». La PR pointe vers le ticket, l’ADR et le résultat de la CI.

## Feuille de route après la livraison

| Rubrique | Entrée |
| --- | --- |
| En production | Version 0.8.0, l’identifiant et le statut ont été vérifiés avec un gros catalogue. |
| Restes ouverts | Le comportement après redémarrage du service reste à vérifier dans le suivi #57. |
| Historique | L’entrée de la version décrit le parcours effectivement vérifié et renvoie à la PR #51. |

L’issue #42 peut être fermée et le suivi #57 rester ouvert. Le prochain intervenant retrouve dans la feuille de route la vérification à reprendre et, dans l’ADR, la raison du choix initial.
