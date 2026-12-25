# Les bases : probabilités et factor graphs

**La question du chapitre :** de quels outils a-t-on besoin pour comprendre un
réseau bayésien ?

Ce chapitre rassemble les notions utilisées dans tout le rapport : trois outils
de probabilités, la notion d'indépendance, puis les factor graphs, dont les
réseaux bayésiens sont un cas particulier. Chaque notion est illustrée par un
exemple simple.

## 1. La probabilité conditionnelle

$P(A \mid B)$ est la probabilité de $A$ une fois que l'on sait que $B$ est
vrai. Elle se lit « probabilité de $A$ sachant $B$ ».

**Exemple.** Avec un dé, la probabilité d'obtenir 6 vaut 1/6. Si l'on sait que
le résultat est pair, il ne reste que 2, 4 et 6 : la probabilité devient 1/3.
Savoir que $B$ est vrai réduit l'ensemble des possibles à $B$, et on regarde
quelle part de $B$ est aussi dans $A$ :

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
$$

Attention : $P(A \mid B)$ et $P(B \mid A)$ sont deux nombres différents. La
probabilité d'avoir de la fièvre quand on a la grippe n'est pas celle d'avoir
la grippe quand on a de la fièvre.

## 2. La règle de la chaîne

En retournant la définition, on obtient la probabilité que plusieurs
événements arrivent ensemble, en les prenant un par un :

$$
P(A, B, C) = P(A) \times P(B \mid A) \times P(C \mid A, B)
$$

**Exemple.** La probabilité qu'il pleuve, qu'il y ait des bouchons et que l'on
soit en retard est : la probabilité qu'il pleuve, fois la probabilité des
bouchons sachant la pluie, fois la probabilité du retard sachant la pluie et
les bouchons.

C'est la règle qu'exploite un réseau bayésien : il découpe une probabilité
compliquée en un produit de petites probabilités conditionnelles.

## 3. La formule de Bayes

Elle permet de remonter d'un effet observé vers sa cause :

$$
P(A \mid B) = \frac{P(B \mid A)\, P(A)}{P(B)}
$$

| Terme | Nom | Sens |
| --- | --- | --- |
| $P(A)$ | probabilité a priori | ce que l'on croit avant d'observer |
| $P(B \mid A)$ | vraisemblance | à quel point l'observation est attendue si $A$ est vrai |
| $P(A \mid B)$ | probabilité a posteriori | ce que l'on croit après avoir observé $B$ |

Le dénominateur se calcule avec la formule des probabilités totales :
$P(B) = P(B \mid A)\, P(A) + P(B \mid \lnot A)\, P(\lnot A)$, où $\lnot A$ se
lit « non $A$ ».

**Un exemple qui piège l'intuition.** Une maladie touche 1 % de la population.
Un test la détecte chez 90 % des malades, mais donne un faux positif chez 5 %
des personnes saines. Une personne testée positive n'a qu'environ **15 %** de
chances d'être malade :

$$
P(\text{malade} \mid \text{positif}) = \frac{0{,}90 \times 0{,}01}{0{,}90 \times 0{,}01 + 0{,}05 \times 0{,}99} \approx 0{,}154
$$

La maladie est rare : sur 1 000 personnes, environ 9 malades sont détectés,
mais environ 50 personnes saines sont aussi positives. L'intuition se trompe
souvent sur ce type de question, et c'est l'une des raisons d'être d'un outil
d'aide à la décision.

## 4. L'indépendance

Deux événements sont **indépendants** quand connaître l'un ne change rien à la
probabilité de l'autre : $P(A \cap B) = P(A)\, P(B)$. Par exemple, deux
lancers de dé.

Ils peuvent aussi être **indépendants sachant** un troisième événement $C$ :
liés en général, ils ne le sont plus une fois $C$ connu.

$$
P(A \cap B \mid C) = P(A \mid C)\, P(B \mid C)
$$

**Exemple.** Deux voisins appellent chacun quand ils entendent une alarme. Leurs
appels sont liés : si l'un appelle, l'autre appellera probablement aussi. Mais
si l'on sait déjà que l'alarme sonne, l'appel de l'un n'apprend plus rien sur
celui de l'autre.

C'est cette idée qui rend les réseaux bayésiens utilisables : chaque variable
ne dépend directement que de quelques autres.

## 5. Les factor graphs

### L'idée

Au lieu de programmer la solution d'un problème, on le **décrit** : quelles
sont les inconnues, quelles valeurs elles peuvent prendre, et quelles
combinaisons sont bonnes ou mauvaises. Un algorithme générique cherche ensuite
les meilleures combinaisons. Cette description s'appelle un **factor graph**
(graphe de facteurs).

**Exemple.** Colorier une carte en trois couleurs, sans que deux régions
voisines aient la même couleur. Les inconnues sont les couleurs des régions,
et chaque frontière est une règle : « ces deux régions doivent être de couleurs
différentes ».

### Le vocabulaire

| Notion | Définition | Dans l'exemple de la carte |
| --- | --- | --- |
| variable | une inconnue, avec son **domaine** (ses valeurs possibles) | la couleur d'une région : rouge, vert ou bleu |
| affectation | un choix de valeur pour chaque variable | un coloriage complet |
| facteur | une fonction qui donne un score positif ou nul à une combinaison de valeurs ; 0 veut dire « interdit » | vaut 1 si deux voisines ont des couleurs différentes, 0 sinon |
| poids d'une affectation | le **produit** de tous les facteurs | vaut 1 si le coloriage respecte toutes les frontières, 0 sinon |

$$
\text{Poids}(x) = \prod_{j} f_j(x)
$$

Comme c'est un produit, un seul facteur nul suffit à rendre le poids nul.

On dessine les variables en ronds et les facteurs en carrés, reliés aux
variables dont ils dépendent.

### Ce que le graphe permet de faire

Le graphe montre directement quelles variables dépendent les unes des autres,
et on peut s'en servir pour calculer plus vite :

- **Les groupes indépendants.** Deux groupes de variables sans lien entre eux se
  traitent séparément : les coûts s'additionnent au lieu de se multiplier.
- **Conditionner.** Fixer une variable à une valeur connue la retire du graphe,
  ce qui peut le couper en morceaux indépendants.
- **La couverture de Markov.** Les voisines d'une variable forment sa couverture
  de Markov : si on les connaît, la variable ne dépend plus du reste. Cette idée
  sert directement pour l'échantillonnage de Gibbs (chapitre 4).
- **Éliminer une variable.** On la fait disparaître en tenant compte de toutes
  ses valeurs : on multiplie les facteurs qui la contiennent, puis on fait la
  somme sur ses valeurs. On obtient un nouveau facteur sur ses voisines.

Pour trouver la meilleure affectation, il existe des méthodes exactes, qui
essaient les valeurs une par une et reviennent en arrière dès qu'une règle est
violée, et des méthodes approchées, plus rapides mais sans garantie. Elles ne
sont pas utilisées dans la suite du projet.

## 6. Le lien avec les réseaux bayésiens

Un réseau bayésien est un factor graph particulier :

- chaque variable a des **parents**, les variables qui l'influencent
  directement, et on dessine une flèche de chaque parent vers elle ;
- chaque facteur est une **probabilité conditionnelle** : celle d'une variable
  sachant ses parents ;
- le poids d'une situation devient sa **probabilité**, calculée par la règle de
  la chaîne.

Le chapitre suivant applique ces outils à un premier exemple complet :
l'alarme.

> **À retenir**
>
> - $P(A \mid B)$ : probabilité de $A$ quand on sait $B$. Ce n'est pas $P(B \mid A)$.
> - La règle de la chaîne découpe une probabilité jointe en un produit de
>   probabilités conditionnelles.
> - La formule de Bayes remonte de l'effet observé vers la cause. Quand la cause
>   est rare, l'intuition surestime souvent sa probabilité.
> - Un réseau bayésien est un factor graph dont les facteurs sont les
>   probabilités de chaque variable sachant ses parents.

## Sources

- Stanford CS221, automne 2019, vidéos « Factor Graphs 1 » et « Factor Graphs 2 » :
  [playlist YouTube](https://www.youtube.com/playlist?list=PLoROMvodv4rO1NB9TD4iUZ3qghGEGtqNX).
- [Aide-mémoire CS221, modèles à variables](https://stanford.edu/~shervine/teaching/cs-221/cheatsheet-variables-models).
