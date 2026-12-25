# Réseaux bayésiens pour la modélisation du risque

Rapport du projet de recherche individuel, INSA, 2026-2027.

## Le contexte

Le service R&D d'une PME de matériel médical souhaite proposer aux maternités
un outil d'aide à la décision : à partir de ce que l'on sait d'une patiente
(son âge, une hypertension, un diabète…), estimer la probabilité d'un
événement comme une césarienne, et voir comment cette probabilité change à
chaque nouvel examen.

Un **réseau bayésien** permet exactement ce raisonnement : il combine des
probabilités conditionnelles et met à jour ses estimations quand on lui donne
des observations. Ce projet consiste à découvrir cette méthode, puis à coder un
prototype en Python.

## À qui s'adresse ce rapport

À un lecteur qui ne connaît pas les réseaux bayésiens. Il part des notions de
base de probabilités, construit la méthode pas à pas, avec un exemple simple
pour chaque idée, puis l'applique à un cas de maternité. L'objectif est qu'un
lecteur puisse reproduire le travail et l'appliquer à son propre domaine.

## Le plan

| Chapitre | La question traitée |
| --- | --- |
| 1. Les bases | De quels outils de probabilités a-t-on besoin ? |
| 2. L'exemple de l'alarme | Comment un réseau raisonne-t-il quand on observe quelque chose ? |
| 3. L'inférence exacte | Comment faire faire ce calcul à un programme ? |
| 4. L'échantillonnage de Gibbs | Comment estimer une probabilité quand le réseau est trop grand ? |
| 5. L'apprentissage des tables | Comment retrouver les chiffres à partir de données, et combien en faut-il ? |

```{toctree}
:maxdepth: 2
:caption: Sommaire

01_probabilites_et_factor_graphs
02_exemple_alarme
03_inference_exacte
04_gibbs
05_apprentissage
sources
```

## Reproduire les résultats

Le code est sur le dépôt
[pri-reseaux-bayesiens](https://github.com/Antoine-La/pri-reseaux-bayesiens).
Depuis la racine du dépôt :

| Commande | Ce qu'elle fait |
| --- | --- |
| `python tests/test_reseau.py` | vérifie toutes les méthodes contre des valeurs connues |
| `python experiences/convergence_gibbs.py` | trace la courbe du chapitre 4 |
| `python experiences/erreur_apprentissage.py` | trace la courbe du chapitre 5 |

Les expériences utilisent `matplotlib`.
