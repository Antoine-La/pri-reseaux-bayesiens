# Vérifications de la classe Reseau : chaque ligne affiche le résultat
# obtenu à côté de la valeur attendue.
# Lancer depuis la racine du dépôt : python tests/test_reseau.py

import os
import sys
import random

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "exemples"))
from classe_reseau import enregistrer_csv, lire_csv
from reseaux import reseau_alarme, reseau_trajet, reseau_grippe, reseau_maternite

random.seed(1)   # même graine = mêmes tirages à chaque lancement

alarme = reseau_alarme()
trajet = reseau_trajet()
grippe = reseau_grippe()
maternite = reseau_maternite()


print("\n--- Inférence exacte (valeurs calculées à la main) ---")

print("alarme    P(C | A)      =", round(alarme.inference("C", {"A": True})[True], 4), "(attendu 0.3736)")
print("alarme    P(C | A, S)   =", round(alarme.inference("C", {"A": True, "S": True})[True], 4), "(attendu 0.0033)")
print("trajet    P(B)          =", round(trajet.inference("B", {})[True], 4), "(attendu 0.52)")
print("trajet    P(R)          =", round(trajet.inference("R", {})[True], 4), "(attendu 0.308)")
print("trajet    P(P | B)      =", round(trajet.inference("P", {"B": True})[True], 4), "(attendu 0.4615)")
print("maternité P(C)          =", round(maternite.inference("C", {})[True], 3), "(attendu 0.211)")
print("maternité P(C | A)      =", round(maternite.inference("C", {"A": True})[True], 3), "(attendu 0.228)")
print("maternité P(C | A, H)   =", round(maternite.inference("C", {"A": True, "H": True})[True], 3), "(attendu 0.594)")
print("maternité P(C | U)      =", round(maternite.inference("C", {"U": True})[True], 3), "(attendu 0.535)")
print("maternité P(D | M)      =", round(maternite.inference("D", {"M": True})[True], 3), "(attendu 0.290)")
print("maternité P(M | C)      =", round(maternite.inference("M", {"C": True})[True], 3), "(attendu 0.169)")
print("maternité P(M | C, U)   =", round(maternite.inference("M", {"C": True, "U": True})[True], 3), "(attendu 0.115)")


print("\n--- tirage() : 100 000 tirages du trajet ---")

N = 100000
nb_bouchons = 0
nb_retards = 0
for i in range(N):
    s = trajet.tirage()
    if s["B"]:
        nb_bouchons = nb_bouchons + 1
    if s["R"]:
        nb_retards = nb_retards + 1

print("Fréquence des bouchons :", nb_bouchons / N, "(attendu 0.52)")
print("Fréquence des retards  :", nb_retards / N, "(attendu 0.308)")


print("\n--- rejet() ---")

print("Rejet P(P | B) :", round(trajet.rejet("P", {"B": True}, 100000)[True], 4))
print("Exact P(P | B) :", round(trajet.inference("P", {"B": True})[True], 4))


print("\n--- gibbs() (10 000 tours, 1 000 de chauffe) ---")

tests = [("grippe    P(G | T)   ", grippe, "G", {"T": True}),
         ("alarme    P(C | A)   ", alarme, "C", {"A": True}),
         ("maternité P(C | A, H)", maternite, "C", {"A": True, "H": True})]

for titre, reseau, requete, obs in tests:
    exact = reseau.inference(requete, obs)[True]
    estime = reseau.gibbs(requete, obs, 10000, 1000)[True]
    print(titre, ": Gibbs =", round(estime, 3), " exact =", round(exact, 3),
          " écart =", round(abs(estime - exact), 3))


print("\n--- apprendre() : 100 000 patients du trajet, passés par un CSV ---")

patients = trajet.generer_donnees(100000)

dossier = os.path.join(os.path.dirname(__file__), "..", "donnees")
os.makedirs(dossier, exist_ok=True)
chemin = os.path.join(dossier, "trajet_100000.csv")
enregistrer_csv(patients, chemin)
relus = lire_csv(chemin)
print("Relecture du CSV identique :", relus == patients)

appris = trajet.apprendre(relus)
for nom in trajet.noms:
    for valeurs_parents in trajet.tables[nom]:
        print(nom, valeurs_parents, ": vraie =", trajet.tables[nom][valeurs_parents],
              " apprise =", round(appris[nom][valeurs_parents], 3))


print("\n--- Lissage de Laplace : 20 patientes de la maternité ---")

petit = maternite.generer_donnees(20)
try:
    maternite.apprendre(petit)
except ValueError as erreur:
    print("Sans lissage :", erreur)

lisse = maternite.apprendre(petit, alpha=1)
print("Avec alpha = 1, table de C :")
for valeurs_parents, p in lisse["C"].items():
    print("  ", valeurs_parents, round(p, 3), " (vraie :", maternite.tables["C"][valeurs_parents], ")")
