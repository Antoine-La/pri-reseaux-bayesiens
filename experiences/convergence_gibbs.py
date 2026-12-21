# Expérience : écart entre Gibbs et le calcul exact selon le nombre de tours.
# Question posée : P(C | A, H) sur le réseau maternité (valeur exacte 0,594).
# Lancer depuis la racine du dépôt : python experiences/convergence_gibbs.py

import os
import sys

import matplotlib.pyplot as plt

# pour pouvoir importer les réseaux qui sont dans le dossier exemples/
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "exemples"))
from reseaux import reseau_maternite

maternite = reseau_maternite()

requete = "C"
observations = {"A": True, "H": True}
exact = maternite.inference(requete, observations)[True]

tailles = [100, 1000, 10000, 100000]
repetitions = 5

ecarts_moyens = []
tous_les_ecarts = []   # pour afficher chaque essai sur la courbe

print("P(C | A, H) exact =", round(exact, 4))
print()
print("tours      écart moyen   écart min   écart max")

for n_tours in tailles:
    chauffe = n_tours // 10    # on jette les 10 % premiers tours
    ecarts = []
    for essai in range(repetitions):
        estime = maternite.gibbs(requete, observations, n_tours, chauffe)[True]
        ecarts.append(abs(estime - exact))
    moyenne = sum(ecarts) / repetitions
    ecarts_moyens.append(moyenne)
    tous_les_ecarts.append(ecarts)
    print(f"{n_tours:<10} {moyenne:<13.4f} {min(ecarts):<11.4f} {max(ecarts):.4f}")

# Courbe
plt.figure(figsize=(7, 4.5))

for n_tours, ecarts in zip(tailles, tous_les_ecarts):
    plt.scatter([n_tours] * len(ecarts), ecarts, color="lightgray", zorder=2)

plt.plot(tailles, ecarts_moyens, "o-", color="tab:green", linewidth=2,
         label="écart moyen sur 5 essais", zorder=3)

# référence théorique : une erreur divisée par 3,16 quand on fait 10 fois plus de tours
reference = [ecarts_moyens[0] * (tailles[0] / n) ** 0.5 for n in tailles]
plt.plot(tailles, reference, "--", color="black", label="pente théorique en 1/√N")

plt.xscale("log")
plt.yscale("log")
plt.xlabel("nombre de tours de Gibbs")
plt.ylabel("écart avec la valeur exacte")
plt.title("Convergence de Gibbs sur P(C | A, H), réseau maternité")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()

dossier_images = os.path.join(os.path.dirname(__file__), "..", "rapport", "source", "images")
os.makedirs(dossier_images, exist_ok=True)
chemin = os.path.join(dossier_images, "convergence_gibbs.png")
plt.savefig(chemin, dpi=150)
print()
print("Courbe enregistrée dans", os.path.normpath(chemin))
