# L'échantillonnage de Gibbs

**La question du chapitre :** comment estimer une probabilité quand le réseau
est trop grand pour le calcul exact ?

Le chapitre précédent se termine sur une limite : l'inférence exacte parcourt
les $2^n$ situations possibles, ce qui devient impossible dès quelques dizaines
de variables. Ce chapitre présente une autre façon de répondre à la même
question : **simuler** un grand nombre de situations au hasard et **compter**.
On obtient une estimation au lieu d'une valeur exacte, mais pour un coût qui ne
dépend plus de $2^n$.

Trois méthodes sont présentées, chacune construite sur la précédente : le
tirage d'une situation, l'estimation par rejet, puis l'échantillonnage de
Gibbs.

Le code est dans
[`exemples/classe_reseau.py`](https://github.com/Antoine-La/pri-reseaux-bayesiens/blob/main/exemples/classe_reseau.py),
l'expérience de convergence dans
[`experiences/convergence_gibbs.py`](https://github.com/Antoine-La/pri-reseaux-bayesiens/blob/main/experiences/convergence_gibbs.py).

## Tirer une situation au hasard

Un réseau bayésien décrit comment les causes produisent les effets. On peut
donc s'en servir pour **fabriquer** une situation, comme on raconterait une
journée : d'abord le temps qu'il fait, puis les bouchons, puis le retard.

On prend les variables dans l'ordre où elles ont été ajoutées, parents d'abord.
Pour chacune, ses parents ont déjà une valeur : on lit la bonne ligne de sa
table, puis on tire vrai avec cette probabilité. On appelle cela le **tirage
ancestral**.

Exemple avec le réseau pluie ($P$), bouchons ($B$), retard ($R$) :

| Variable | Ligne lue dans la table | Nombre tiré | Résultat |
| --- | --- | --- | --- |
| $P$ | $P(\text{pluie}) = 0{,}3$ | 0,71 | 0,71 ≥ 0,3 : pas de pluie |
| $B$ | $P(B \mid \text{pas de pluie}) = 0{,}4$ | 0,25 | 0,25 < 0,4 : bouchons |
| $R$ | $P(R \mid \text{bouchons}) = 0{,}5$ | 0,62 | 0,62 ≥ 0,5 : pas de retard |

Tirer « vrai avec la probabilité $p$ » se fait en une ligne : on tire un nombre
au hasard entre 0 et 1, et on répond vrai s'il est plus petit que $p$.

```python
situation[nom] = random.random() < p_vrai
```

**Vérification** : sur 100 000 tirages, les bouchons apparaissent dans 52,1 %
des cas et le retard dans 30,6 %. Le calcul exact donne 52 % et 30,8 %.

## L'estimation par rejet

Pour estimer $P(\text{pluie} \mid \text{bouchons})$, on tire beaucoup de
situations, on **jette** celles où il n'y a pas de bouchons, et on compte la
proportion de pluie parmi celles qui restent :

$$
P(\text{pluie} \mid \text{bouchons}) \approx
\frac{\text{nombre de tirages gardés avec pluie}}{\text{nombre de tirages gardés}}
$$

Sur 100 000 tirages, la méthode donne 0,464 pour une valeur exacte de 0,4615.

**Sa limite** : on ne garde qu'une proportion $P(\text{observations})$ des
tirages. Pour les bouchons, c'est 52 %. Pour l'alarme, c'est
$P(A) \approx 0{,}0025$ : sur 100 000 tirages, environ 250 seulement servent,
et l'estimation devient très instable. Or en médecine, on raisonne justement à
partir d'observations, souvent combinées et rares. C'est le défaut que Gibbs
corrige.

## L'idée de Gibbs

Au lieu de tirer des situations au hasard puis de jeter celles qui ne
conviennent pas, on **impose** les observations dès le départ, et on ne fait
varier que les autres variables. Aucun tirage n'est perdu.

On part d'une situation qui respecte les observations, puis on répète :

1. Prendre une variable non observée.
2. La retirer au hasard, **sachant la valeur de toutes les autres**.
3. Passer à la variable suivante.

Un **tour** correspond à un passage sur toutes les variables non observées. La
situation évolue ainsi pas à pas. Au bout d'un grand nombre de tours, la
proportion de tours où la requête est vraie tend vers la probabilité cherchée.

## Tirer une variable sachant toutes les autres

C'est le seul calcul nouveau. On veut $P(X = \text{vrai} \mid \text{toutes les autres})$.
On calcule la probabilité de la situation complète deux fois, avec la règle de
la chaîne du chapitre précédent : une fois avec $X$ vrai, une fois avec $X$
faux. Comme les autres variables sont les mêmes dans les deux cas, il suffit de
normaliser :

$$
P(X = \text{vrai} \mid \text{reste}) =
\frac{P(X = \text{vrai}, \text{reste})}{P(X = \text{vrai}, \text{reste}) + P(X = \text{faux}, \text{reste})}
$$

**Exemple** avec l'alarme : on observe que l'alarme sonne ($A$ vrai), et la
situation en cours contient « pas de séisme » ($S$ faux). On retire $C$
(cambriolage).

| | $P(C)$ | $P(S = \text{faux})$ | $P(A \mid C, S)$ | Produit |
| --- | --- | --- | --- | --- |
| $C$ vrai | 0,001 | 0,998 | 0,94 | 0,000938 |
| $C$ faux | 0,999 | 0,998 | 0,001 | 0,000997 |

$$
P(C = \text{vrai} \mid S = \text{faux}, A = \text{vrai}) =
\frac{0{,}000938}{0{,}000938 + 0{,}000997} \approx 0{,}485
$$

On tire alors $C$ vrai avec la probabilité 0,485.

**Remarque utile** : le facteur $P(S = \text{faux}) = 0{,}998$ est le même sur
les deux lignes, donc il disparaît dans la division. Seuls comptent les
facteurs qui contiennent $X$ : sa propre table et celles de ses enfants. Pour
retirer une variable, on n'a donc besoin que de son voisinage dans le graphe,
quelle que soit la taille du réseau.

## La période de chauffe

La situation de départ est obtenue par un tirage ordinaire, puis on force les
observations. Elle peut être peu réaliste, par exemple « ni cambriolage ni
séisme, mais l'alarme sonne ». Les premiers tours en gardent la trace. On les
laisse donc passer sans les compter : c'est la **chauffe**. Dans ce projet, on
ignore les 10 % premiers tours.

## La traduction en Python

Quatre méthodes s'ajoutent à la classe `Reseau` :

| Méthode | Rôle |
| --- | --- |
| `tirage()` | tirage ancestral d'une situation complète |
| `rejet(requete, observations, N)` | estimation par rejet sur N tirages |
| `tirer_une_variable(nom, situation)` | retire une variable sachant toutes les autres, en appelant deux fois `proba_situation` |
| `gibbs(requete, observations, n_tours, chauffe)` | l'algorithme complet |

```python
maternite.gibbs("C", {"A": True, "H": True}, 10000, 1000)
# {True: 0.592, False: 0.408}   (valeur exacte : 0.594)
```

## Le réseau maternité

Pour tester Gibbs sur un exemple plus proche du sujet, le projet utilise un
petit réseau de six variables autour de la césarienne. Ses flèches et ses
chiffres ont été **choisis pour être plausibles**, pas tirés d'une étude
médicale : il sert d'exemple, et ses limites sont discutées au chapitre 5.

| Variable | Signification | Parents | $P(\text{vrai} \mid \text{parents})$ |
| --- | --- | --- | --- |
| $A$ | âge de la mère ≥ 35 ans | aucun | 0,25 |
| $U$ | utérus cicatriciel (césarienne antérieure) | aucun | 0,12 |
| $H$ | hypertension | $A$ | 0,10 si $A$, 0,05 sinon |
| $D$ | diabète | $A$ | 0,20 si $A$, 0,10 sinon |
| $M$ | macrosomie (bébé de plus de 4 kg) | $D$ | 0,20 si $D$, 0,07 sinon |
| $C$ | césarienne | $H$, $M$, $U$ | de 0,12 (aucun facteur) à 0,90 (les trois) |

```
     Âge (A)
     /     \
    ▼       ▼
 H (hyper.)  D (diabète)          U (utérus cicatriciel)
    \         \                    /
     \         ▼                  /
      \     M (macrosomie)       /
       \        |               /
        ▼       ▼              ▼
             C (césarienne)
```

La question utilisée dans la suite : **une patiente de 35 ans ou plus est
hypertendue ; quelle est la probabilité d'une césarienne ?** La valeur exacte,
calculée par `inference()`, vaut $P(C \mid A, H) \approx 0{,}594$.

## Vérification

Avec 10 000 tours, dont 1 000 de chauffe, sur un lancement :

| Réseau | Question | Exact | Gibbs |
| --- | --- | --- | --- |
| Diagnostic | $P(G \mid T)$ | 0,363 | 0,358 |
| Alarme | $P(C \mid A)$ | 0,374 | 0,382 |
| Maternité | $P(C \mid A, H)$ | 0,594 | 0,592 |

Le résultat change légèrement à chaque lancement, puisqu'il dépend du hasard.

## Combien de tours faut-il ?

Pour mesurer la précision, on compare Gibbs à la valeur exacte sur la question
$P(C \mid A, H)$ du réseau maternité, avec 100, 1 000, 10 000 et 100 000 tours.
Chaque taille est répétée 5 fois, car le résultat varie d'un essai à l'autre.

| Tours | Écart moyen avec la valeur exacte |
| --- | --- |
| 100 | 0,046 |
| 1 000 | 0,021 |
| 10 000 | 0,0046 |
| 100 000 | 0,0009 |

```{image} images/convergence_gibbs.png
:alt: Écart entre Gibbs et la valeur exacte selon le nombre de tours
:width: 90%
```

Les points gris sont les essais individuels, la ligne verte leur moyenne.
Les deux axes sont en échelle logarithmique.

**Lecture de la courbe** :

- L'écart diminue régulièrement quand on augmente le nombre de tours. La
  méthode converge bien vers la valeur exacte.
- La pente suit la droite en pointillés, qui correspond à une erreur
  proportionnelle à $1/\sqrt{N}$ : faire 10 fois plus de tours divise l'erreur
  par environ 3. C'est le comportement attendu de toute méthode qui estime une
  proportion en comptant.
- Pour une précision de l'ordre du centième, quelques milliers de tours
  suffisent. Sur ce réseau, 10 000 tours prennent moins d'une seconde.
- Avec peu de tours, les essais sont très dispersés : un seul lancement à 100
  tours peut se tromper de 0,07.

## Limites

- **Les tours successifs se ressemblent** : on ne change qu'une variable à la
  fois. Il faut donc plus de tours que de tirages indépendants pour la même
  précision.
- **Les probabilités nulles** : si une table contient 0 ou 1, certaines
  situations sont impossibles et la chaîne peut rester bloquée. Ce n'est pas le
  cas des réseaux de ce projet.
- **Le résultat est approché** : sur les petits réseaux, l'inférence exacte
  reste préférable. Gibbs devient indispensable quand le réseau est trop grand
  pour énumérer les $2^n$ situations.

> **À retenir**
>
> - On peut estimer une probabilité en tirant beaucoup de situations au hasard
>   et en comptant.
> - Le rejet jette les tirages qui contredisent les observations : il devient
>   inutilisable quand les observations sont rares.
> - Gibbs fixe les observations et retire les autres variables une par une,
>   chacune sachant toutes les autres. Aucun tirage n'est perdu.
> - L'erreur diminue en $1/\sqrt{N}$ : 10 fois plus de tours divisent l'erreur
>   par 3 environ.

## Sources

- Stanford CS221, automne 2019, vidéo « Bayesian Networks 2 – Forward-Backward »,
  partie sur l'échantillonnage de Gibbs :
  [playlist YouTube](https://www.youtube.com/playlist?list=PLoROMvodv4rO1NB9TD4iUZ3qghGEGtqNX).
- [Slides CS221, Markov networks et Gibbs](https://stanford-cs221.github.io/spring2024-extra/modules/bayesian-networks/markov-bayesnets1.pdf).
