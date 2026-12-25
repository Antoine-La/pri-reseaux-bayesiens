# Apprendre les tables à partir de données

**La question du chapitre :** si l'on ne connaît pas les chiffres des tables,
comment les retrouver à partir de dossiers de patientes ?

Jusqu'ici, toutes les tables étaient écrites à la main. Dans un vrai projet,
personne ne connaît $P(\text{césarienne} \mid \text{hypertension, macrosomie, utérus cicatriciel})$ :
il faut l'**apprendre** à partir de données. Ce chapitre montre comment, puis
répond à une question pratique : combien de patientes faut-il pour que l'outil
soit fiable ?

Le code est dans
[`exemples/classe_reseau.py`](https://github.com/Antoine-La/pri-reseaux-bayesiens/blob/main/exemples/classe_reseau.py),
l'expérience dans
[`experiences/erreur_apprentissage.py`](https://github.com/Antoine-La/pri-reseaux-bayesiens/blob/main/experiences/erreur_apprentissage.py).

## Ce que l'on sait, ce que l'on cherche

On connaît la **structure** du réseau, c'est-à-dire les flèches : on sait que
la pluie influe sur les bouchons et que les bouchons influent sur le retard.
On ne connaît pas les **chiffres** des tables.

En revanche, on dispose de données : une ligne par observation, une colonne par
variable. Pour le trajet, chaque ligne est une journée :

| Jour | Pluie | Bouchons |
| --- | --- | --- |
| 1 | oui | oui |
| 2 | non | non |
| 3 | oui | oui |
| 4 | non | oui |
| 5 | non | non |
| 6 | oui | non |
| 7 | non | oui |
| 8 | non | non |
| 9 | non | oui |
| 10 | non | non |

**Apprendre**, c'est retrouver les chiffres des tables à partir de ce tableau.

## Apprendre en comptant

Pour remplir la case $P(\text{bouchons} \mid \text{pluie})$, on fait ce que
ferait n'importe qui :

1. On ne garde que les jours de pluie : les jours 1, 3 et 6, soit **3 jours**.
2. Parmi eux, on compte les jours avec bouchons : les jours 1 et 3, soit **2 jours**.
3. On divise : $P(\text{bouchons} \mid \text{pluie}) = 2/3 \approx 0{,}67$.

On recommence pour chaque case de chaque table. Les jours sans pluie sont 7,
dont 3 avec bouchons, donc $P(\text{bouchons} \mid \text{pas de pluie}) = 3/7 \approx 0{,}43$.
Pour une variable sans parent, on compte simplement sur toutes les lignes :
$P(\text{pluie}) = 3/10$.

De façon générale, pour une variable $X$ et une combinaison $u$ de valeurs de
ses parents :

$$
P(X = \text{vrai} \mid \text{parents} = u) = \frac{N(X = \text{vrai et parents} = u)}{N(\text{parents} = u)}
$$

où $N(\dots)$ est le nombre de lignes qui vérifient la condition.

### Pourquoi compter est le bon choix

Supposons que la vraie valeur de $P(\text{bouchons} \mid \text{pluie})$ soit
$p$. La probabilité d'observer exactement ce que l'on a vu sur les 3 jours de
pluie (bouchons, bouchons, pas de bouchons) vaut $p \times p \times (1 - p)$.
Essayons quelques valeurs :

| $p$ | $p^2(1-p)$ |
| --- | --- |
| 0,5 | 0,125 |
| 0,67 | **0,148** |
| 0,8 | 0,128 |

La valeur qui rend les données observées **les plus probables** est justement
$2/3$, la fréquence comptée. C'est le principe du **maximum de
vraisemblance** : on choisit les tables qui expliquent le mieux les données.
Grâce à la règle de la chaîne, chaque case de chaque table se traite
séparément, et la réponse est à chaque fois la fréquence.

## Le problème des cases vides

Compter marche bien avec beaucoup de données. Avec peu de données, deux
problèmes apparaissent.

**Un exemple sur 20 patientes.** Parmi 20 patientes, 14 ont moins de 35 ans, et
aucune d'elles n'est hypertendue. Le comptage donne :

$$
P(\text{hypertension} \mid \text{moins de 35 ans}) = \frac{0}{14} = 0
$$

Le réseau conclut qu'une patiente jeune ne peut **jamais** être hypertendue.
C'est faux : c'est rare, mais on n'en a simplement pas croisé dans ces 14
dossiers. Et ce 0 a une conséquence grave : la probabilité d'une situation est
un produit, donc toute patiente jeune et hypertendue aurait une probabilité
nulle. Le jour où une telle patiente arrive, l'outil répond « situation
impossible ».

**Une combinaison jamais vue.** Pire, si aucune patiente ne présente une
combinaison de parents, par exemple hypertension, macrosomie et utérus
cicatriciel en même temps, on obtient $0/0$ : la case ne peut même pas être
calculée.

## Le lissage de Laplace

L'idée : **avant de regarder les données, on fait comme si on avait déjà vu un
cas « oui » et un cas « non »** dans chaque case. On ajoute 1 au compte des
« oui », et 2 au total :

$$
P(X = \text{vrai} \mid \text{parents} = u) = \frac{N(X = \text{vrai et parents} = u) + 1}{N(\text{parents} = u) + 2}
$$

Plus généralement, on ajoute $\alpha$ au numérateur et $2\alpha$ au
dénominateur. Avec $\alpha = 0$, on retrouve le comptage simple.

| Cas | Sans lissage | Avec Laplace ($\alpha = 1$) | En mots |
| --- | --- | --- | --- |
| 0 hypertendue sur 14 | $0/14 = 0$ | $1/16 \approx 0{,}06$ | « rare », au lieu de « impossible » |
| 3 hypertendues sur 6 | $3/6 = 0{,}5$ | $4/8 = 0{,}5$ | aucun changement |
| 0 hypertendue sur 140 | $0/140 = 0$ | $1/142 \approx 0{,}007$ | très rare, le lissage ne pèse presque plus |
| combinaison jamais vue | $0/0$, impossible | $1/2 = 0{,}5$ | « on ne sait pas » |

Deux remarques :

- **Le lissage s'efface tout seul** quand les données augmentent : ajouter 1 à
  un compte de 10 000 ne change presque rien.
- **Le lissage n'invente pas d'information.** Une combinaison jamais vue vaut
  0,5, quelle que soit sa vraie valeur. Il évite le plantage, mais seules
  davantage de données permettent d'apprendre les cas rares.

## La traduction en Python

Quatre fonctions s'ajoutent au projet :

| Fonction | Rôle |
| --- | --- |
| `generer_donnees(N)` | fabrique N patientes avec `tirage()` (chapitre 4) |
| `enregistrer_csv(donnees, chemin)` | écrit les patientes dans un fichier CSV : une colonne par variable, une ligne par patiente, 1 pour vrai et 0 pour faux |
| `lire_csv(chemin)` | relit ce fichier |
| `apprendre(donnees, alpha)` | compte et divise pour chaque case de chaque table, avec le lissage $\alpha$ |

`apprendre()` parcourt chaque variable, puis chaque combinaison de valeurs de
ses parents, compte les patientes concernées et celles où la variable est
vraie, puis divise. Elle renvoie les tables au même format que celui
utilisé pour construire le réseau, ce qui permet de reconstruire directement un
réseau appris.

Le format CSV sépare les données de l'algorithme : la même fonction
`apprendre()` fonctionne sur des patientes fabriquées comme sur un fichier de
vraies données.

**Vérification.** On génère 100 000 journées avec le réseau du trajet, on les
enregistre en CSV, on les relit, puis on réapprend les tables :

| Case | Vraie valeur | Valeur apprise |
| --- | --- | --- |
| $P(\text{pluie})$ | 0,3 | 0,302 |
| $P(\text{bouchons} \mid \text{pluie})$ | 0,8 | 0,799 |
| $P(\text{bouchons} \mid \text{pas de pluie})$ | 0,4 | 0,403 |
| $P(\text{retard} \mid \text{bouchons})$ | 0,5 | 0,497 |
| $P(\text{retard} \mid \text{pas de bouchons})$ | 0,1 | 0,099 |

Avec beaucoup de données, le comptage retrouve les tables à 0,003 près.

## Combien de patientes faut-il ?

C'est la question posée par l'encadrant : à partir de combien de dossiers
l'outil devient-il fiable ?

### Pourquoi des données synthétiques

Pour mesurer une erreur, il faut connaître la bonne réponse. On utilise donc
le réseau maternité du chapitre 4, dont on connaît les vraies tables, pour
**fabriquer** des patientes. On réapprend ensuite les tables à partir de ces
patientes seules, et on compare aux vraies. Avec de vraies données, on ne
connaîtrait pas les vraies tables et on ne pourrait pas mesurer l'erreur.

### L'expérience

Pour chaque nombre de patientes (de 50 à 100 000), on répète 5 fois :

1. générer les patientes ;
2. apprendre les tables avec $\alpha = 1$ ;
3. mesurer l'**erreur sur les tables** : l'écart moyen entre valeur apprise et
   vraie valeur, sur les 16 cases du réseau ;
4. mesurer l'**erreur sur une vraie question** : on reconstruit le réseau avec
   les tables apprises, on calcule $P(C \mid A, H)$ et on compare à 0,594.

On fait la moyenne des 5 essais, car le résultat dépend des patientes tirées.

### Les résultats

| Patientes | Erreur sur les tables | Erreur sur $P(C \mid A, H)$ |
| --- | --- | --- |
| 50 | 0,125 | 0,173 |
| 100 | 0,092 | 0,063 |
| 500 | 0,074 | 0,038 |
| 1 000 | 0,052 | 0,070 |
| 5 000 | 0,032 | 0,031 |
| 10 000 | 0,016 | 0,012 |
| 50 000 | 0,008 | 0,003 |
| 100 000 | 0,008 | 0,005 |

```{image} images/erreur_apprentissage.png
:alt: Erreur des tables apprises selon le nombre de patientes
:width: 90%
```

Les deux axes sont en échelle logarithmique. La ligne pointillée marque une
erreur de 0,01, soit un point de pourcentage.

**Lecture de la courbe :**

- **Plus on a de patientes, plus l'apprentissage est juste.** Avec 50
  patientes, l'erreur dépasse 0,1 : le réseau appris est inutilisable.
- **Pour la question clinique, environ 10 000 patientes suffisent** pour une
  erreur proche de 0,01.
- **Pour que toutes les tables soient justes à 0,01 près, il en faut environ
  50 000.**
- **Les zigzags viennent du hasard** : avec seulement 5 essais par taille, une
  série de patientes peu représentative suffit à faire remonter un point. La
  tendance générale reste nette.

### Pourquoi il en faut autant : les cas rares

Le détail des cases avec 10 000 patientes explique l'écart entre les deux
courbes :

| Case | Patientes concernées | Vraie valeur | Valeur apprise |
| --- | --- | --- | --- |
| $P(A)$, âge ≥ 35 ans | 10 000 | 0,25 | 0,253 |
| $P(C)$ sans aucun facteur de risque | 7 620 | 0,12 | 0,124 |
| $P(C)$ avec hypertension, macrosomie et utérus cicatriciel | **13** | 0,90 | 0,867 |

Les cases fréquentes sont apprises presque parfaitement. Mais la combinaison
des trois facteurs de risque ne concerne que 13 patientes sur 10 000 : sa case
est apprise sur très peu de cas, et c'est elle qui tire l'erreur moyenne vers
le haut.

**Le nombre de patientes nécessaire dépend surtout de la combinaison la plus
rare dont on a besoin**, pas du nombre de variables du réseau.

## Limites du modèle

Ces résultats valent pour le réseau maternité tel qu'il a été construit. Ce
réseau est un exemple plausible, pas un modèle médical validé :

- **Il manque probablement des flèches.** Chaque flèche absente est une
  hypothèse d'indépendance. Le réseau suppose par exemple que l'âge n'influe sur
  la césarienne qu'à travers l'hypertension et la macrosomie. Or des études
  montrent que l'âge maternel est associé à la césarienne de façon indépendante,
  même en tenant compte des autres facteurs. Une flèche directe de $A$ vers $C$
  serait donc justifiée.
- **Des causes communes ne sont pas représentées.** Le surpoids favorise à la
  fois l'hypertension, le diabète et la macrosomie. Comme il n'est pas dans le
  réseau, ces variables paraissent moins liées qu'elles ne le sont. De même,
  l'âge augmente la probabilité d'avoir déjà eu une césarienne ($U$), alors que
  $U$ n'a pas de parent ici.
- **Les chiffres sont inventés.** Les nombres de patientes obtenus donnent un
  ordre de grandeur, pas une valeur à appliquer à une vraie maternité.
- **Ajouter des flèches a un coût.** Avec une flèche $A \to C$, la table de $C$
  passerait de 8 à 16 cases, et il faudrait encore plus de patientes pour la
  remplir.

**Une piste : de vraies données.** Aux États-Unis, le CDC publie chaque année un
fichier anonymisé de toutes les naissances, qui contient l'âge de la mère, le
diabète, l'hypertension, une césarienne antérieure, le poids de naissance et le
mode d'accouchement, soit les six variables du réseau. Grâce au format CSV, il
suffirait de convertir ce fichier pour appeler la même fonction `apprendre()`,
puis de vérifier si les flèches du réseau sont cohérentes avec les données.

> **À retenir**
>
> - On connaît les flèches, on apprend les chiffres : chaque case d'une table
>   est une fréquence comptée dans les données.
> - Cette fréquence est la valeur qui rend les données les plus probables
>   (maximum de vraisemblance).
> - Avec peu de données, le comptage donne des 0 ou des $0/0$. Le lissage de
>   Laplace ajoute un cas « oui » et un cas « non » fictifs dans chaque case.
> - Sur le réseau maternité, environ 10 000 patientes suffisent pour une
>   question courante, et environ 50 000 pour que toutes les tables soient
>   justes, à cause des combinaisons rares.

## Sources

- Stanford CS221, automne 2019, vidéo « Bayesian Networks 3 – Maximum
  Likelihood » :
  [playlist YouTube](https://www.youtube.com/playlist?list=PLoROMvodv4rO1NB9TD4iUZ3qghGEGtqNX).
- [Slides CS221, Bayesian networks III](https://stanford-cs221.github.io/spring2024-extra/modules/bayesian-networks/bayesnets3.pdf).
- Étude sur l'âge maternel et la césarienne pendant le travail (2021) :
  [PubMed 34167425](https://pubmed.ncbi.nlm.nih.gov/34167425).
- Fichier des naissances américaines du CDC,
  [guide d'utilisation 2025](https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/DVS/natality/UserGuide2025.pdf).
