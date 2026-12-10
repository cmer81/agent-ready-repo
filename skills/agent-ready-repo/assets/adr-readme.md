# Décisions d'architecture (ADR)

Un fichier par décision, `NNNN-titre.md`, numérotation continue, modèle : [0000-template.md](0000-template.md).

- Un ADR **Accepté** fait foi : on ne code rien qui le contredise.
- Un ADR **Proposé** est un brouillon : [rôle] le tranche avant le premier code.
- Pour changer d'avis, on écrit un nouvel ADR, qui fait passer l'ancien à **Remplacé par**.

**Suivi** : un ADR qui entraîne du travail nomme le ticket ou l'epic qui le planifie. C'est ce ticket qui porte le jalon, donc la version visée, et l'avancement. Le statut reste dans l'ADR ; le ticket renvoie à l'ADR sans le recopier. Un ADR sans travail le dit : `aucun — <raison>`.

<!--
Si possible, générer ce tableau par un script et faire échouer la CI quand il n'est pas à jour :
un index tenu à la main finit toujours par mentir.
-->

| ADR | Décision | Statut | Suivi |
| --- | --- | --- | --- |
| [0001](0001-….md) | [Première ligne de l'ADR] | [Statut] | [#NNN ou aucun — raison] |
