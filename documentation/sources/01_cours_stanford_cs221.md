# Cours de référence — Stanford CS221 (automne 2019)

Playlist donnée comme point de départ :
https://www.youtube.com/playlist?list=PLoROMvodv4rO1NB9TD4iUZ3qghGEGtqNX

Cinq des 19 vidéos portent sur le sujet.

## Vidéos

| Date | Ressource | Utilité | Commentaire |
| --- | --- | --- | --- |
| 17/11/2026 | Factor Graphs 1 – Constraint Satisfaction Problems | Nécessaire | Vidéo très instructive. Elle m'a permis de bien éclaircir ce que je n'avais pas compris en lisant le document seul CS221 sur les factor graphs. La notion est maintenant plutôt claire et je comprends que son lien avec les réseaux bayésiens est qu'en fait les réseaux bayésiens sont un factor graph particulier où chaque facteur est une probabilité conditionnelle, et le poids d'une affectation devient sa probabilité. |
| 18/11/2026 | Factor Graphs 2 – Conditional Independence | Nécessaire | Vidéo très instructive. Elle m'a permis d'introduire et comprendre comment réduire les temps de calcul et les différentes méthodes pour résoudre ces graphs plus facilement. Cela m'a également fait comprendre la notion d'indépendance, l'indépendance conditionnelle, le conditionnement et l'élimination de variables. |
| 23/11/2026 | Bayesian Networks 1 – Inference | Utile | Plusieurs autres exemples de réseaux bayésiens et bonne introduction à la notion. Certaines notions portant notamment sur les factors graphs n'ont pas été super utiles étant donné que je les avais déjà vu la semaine dernière mais plusieurs notions ont été introduites et sont importntes comme la normalisatin locale |
| 30/11/2026 | Bayesian Networks 2 – Forward-Backward | Utile | Skip d ela partie sur Markov discret, rappels sur les réseaux bayésiens et initiation à Gibbs, comment ça marche et comment c'est implémenté, vidéo utile et intéressante mais notions de gibbs à approfondir pour mieux comprendre de quoi il retourne|
| | Bayesian Networks 3 – Maximum Likelihood | | |

## Supports écrits

| Date | Ressource | Lien | Utilité | Commentaire |
| --- | --- | --- | --- | --- |
| 16/11/2026 | Aide-mémoire, modèles à variables | https://stanford.edu/~shervine/teaching/cs-221/cheatsheet-variables-models | Moyenne | Résumé condensé des notions essentielles à voir dans les vidéos, certaines notions encore un peu obscures, à relire après avoir vu toutes les vidéos nécessaires mais bonne première approche des notions. |
| | Slides, Bayesian networks I | https://web.stanford.edu/class/archive/cs/cs221/cs221.1196/lectures/bayes1.pdf | | |
| | Slides, Markov networks et Gibbs | https://stanford-cs221.github.io/spring2024-extra/modules/bayesian-networks/markov-bayesnets1.pdf | | |
| | Slides, Bayesian networks III | https://stanford-cs221.github.io/spring2024-extra/modules/bayesian-networks/bayesnets3.pdf | | |

## Fiches personnelles

Fiches de synthèse et d'exercices préparées avec l'assistant Claude à partir des
vidéos et de mes questions. Elles sont en PDF, hors du dépôt.

| Date | Fiche | Utilité | Commentaire |
| --- | --- | --- | --- |
| 16/11/2026 | Rappels de probabilités et formule de Bayes, avec exercices | Nécessaire | Bon rappel sur les probabilités et exercices papier à faire qui m'ont bien aidé à comprendre la formule de Bayes et les réseaux bayésiens à petite échelle, notamment l'exercice sur le dépistage qui m'a permis de me rendre compte que l'intuition sur les probabilités est parfois biaisée. |
| 17/11/2026 | Synthèse de la vidéo Factor Graphs 1, avec exercices de calcul de poids | Nécessaire | Fiche résumé de la vidéo et de ce que j'ai compris sur les factor graphs, co-créée avec Claude en fonction de mes questions et de mes incompréhensions sur la vidéo. |
| 18/11/2026 | Synthèse de la vidéo Factor Graphs 2, avec exercices d'élimination de variables | Nécessaire | Fiche résumé de la vidéo et de ce que j'ai compris sur les factor graphs, co-créée avec Claude en fonction de mes questions et de mes incompréhensions sur la vidéo. |
| 20/11/2026 | Problème de l'alarme : énoncé guidé et corrigé | | |
