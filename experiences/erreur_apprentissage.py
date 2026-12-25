# Expérience : combien de patientes faut-il pour bien apprendre les tables ?
# On génère des patientes avec le réseau maternité (dont on connaît les vraies
# tables), on réapprend les tables à partir de ces patientes, et on mesure l'erreur.
# Lancer depuis la racine du dépôt : python experiences/erreur_apprentissage.py

import os
import sys
import random

import matplotlib.pyplot as plt

# pour pouvoir importer la classe et les réseaux qui sont dans le dossier exemples/
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "exemples"))
from classe_reseau import Reseau
from reseaux import reseau_maternite


def erreur_tables(vraies, apprises):
    # écart absolu moyen sur toutes les cases de toutes les tables
    somme = 0
    nb_cases = 0
    for nom in vraies:
        for valeurs_parents in vraies[nom]:
            somme += abs(apprises[nom][valeurs_parents] - vraies[nom][valeurs_parents])
            nb_cases += 1
    return somme / nb_cases


def reseau_avec_tables(modele, tables):
    # même structure que le modèle (mêmes flèches), mais avec les tables apprises
    nouveau = Reseau()
    for nom in modele.noms:
        nouveau.ajouter_variable(nom, modele.parents[nom], tables[nom])
    return nouveau


random.seed(1)   # mêmes patientes à chaque lancement

maternite = reseau_maternite()
requete = "C"
observations = {"A": True, "H": True}
exact = maternite.inference(requete, observations)[True]

tailles = [50, 100, 500, 1000, 5000, 10000, 50000, 100000]
repetitions = 5
alpha = 1

erreurs_tables = []      # erreur moyenne sur les tables, pour chaque taille
erreurs_question = []    # erreur moyenne sur P(C | A, H), pour chaque taille

print("P(C | A, H) avec les vraies tables =", round(exact, 3))
print()
print("patientes   erreur tables   erreur sur P(C | A, H)")

for N in tailles:
    total_tables = 0
    total_question = 0
    for essai in range(repetitions):
        patientes = maternite.generer_donnees(N)
        apprises = maternite.apprendre(patientes, alpha)

        total_tables += erreur_tables(maternite.tables, apprises)

        appris = reseau_avec_tables(maternite, apprises)
        estime = appris.inference(requete, observations)[True]
        total_question += abs(estime - exact)

    erreurs_tables.append(total_tables / repetitions)
    erreurs_question.append(total_question / repetitions)
    print(f"{N:<11} {erreurs_tables[-1]:<15.4f} {erreurs_question[-1]:.4f}")

# à partir de combien de patientes l'erreur sur les tables passe sous 0,01 ?
seuil = 0.01
premier = None
for N, e in zip(tailles, erreurs_tables):
    if e < seuil:
        premier = N
        break
print()
if premier is None:
    print("L'erreur sur les tables ne passe pas sous", seuil, "avec", tailles[-1], "patientes")
else:
    print("L'erreur sur les tables passe sous", seuil, "à partir de", premier, "patientes")

# Courbes
plt.figure(figsize=(7, 4.5))
plt.plot(tailles, erreurs_tables, "o-", color="tab:green", linewidth=2,
         label="erreur moyenne sur les tables")
plt.plot(tailles, erreurs_question, "s-", color="tab:blue", linewidth=2,
         label="erreur sur P(C | A, H)")
plt.axhline(seuil, color="gray", linestyle="--", label="seuil 0,01")
plt.xscale("log")
plt.yscale("log")
plt.xlabel("nombre de patientes")
plt.ylabel("erreur (écart absolu moyen)")
plt.title("Apprentissage des tables du réseau maternité (alpha = 1, 5 essais)")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()

dossier_images = os.path.join(os.path.dirname(__file__), "..", "rapport", "source", "images")
os.makedirs(dossier_images, exist_ok=True)
chemin = os.path.join(dossier_images, "erreur_apprentissage.png")
plt.savefig(chemin, dpi=150)
print("Courbe enregistrée dans", os.path.normpath(chemin))
