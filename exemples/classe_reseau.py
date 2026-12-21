from itertools import product
import random
import csv
import os

class Reseau:
    def __init__(self):
        self.noms = []
        self.parents = {}
        self.tables = {}

    def ajouter_variable(self, nom, parents, tables):
        for parent in parents:
            if parent not in self.noms:
                raise ValueError(f"Le parent {parent} de {nom} n'a pas encore été ajouté")
        self.noms.append(nom)
        self.parents[nom] = parents
        self.tables[nom] = tables


    def proba_situation(self, situation):
        resultat = 1.0
        for nom in self.noms:
            # valeurs des parents de cette variable dans la situation,
            valeurs_parents = tuple(situation[p] for p in self.parents[nom])
            # P(nom = vrai | ses parents), lu dans la table
            p_vrai = self.tables[nom][valeurs_parents]
            # on multiplie par P(vrai) ou par P(faux) selon la valeur de la variable
            if situation[nom]:
                resultat = resultat * p_vrai
            else:
                resultat = resultat * (1 - p_vrai)
        return resultat


    def loi_jointe(self):

        jointe = {}
        for valeurs in product([True, False], repeat = len(self.noms)):
            situation = dict(zip(self.noms, valeurs))
            jointe[valeurs] = self.proba_situation(situation)
        return jointe


    def inference(self, requete, observations):

        loi_jointe = self.loi_jointe()
        totaux = {True: 0.0, False: 0.0}
        for valeurs, p in loi_jointe.items():
            situation = dict(zip(self.noms, valeurs))

            compatible = True
            for v, val in observations.items():
                if situation[v] != val:
                    compatible = False

            if compatible:
                valeur_requete = situation[requete]
                totaux[valeur_requete] += p

        somme = totaux[True] + totaux[False]
        if somme == 0:
            raise ValueError("Ces observations sont impossibles dans ce réseau")
        else:
            return {True: totaux[True] / somme, False: totaux[False] / somme}

    def tirage(self):
        situation = {}
        for nom in self.noms:
    
            valeurs_parents = tuple(situation[p] for p in self.parents[nom])
            p_vrai = self.tables[nom][valeurs_parents]
            situation[nom] = random.random() < p_vrai

        return situation

    def rejet(self, requete, observation, N):
        nb_tirage_garde = 0
        nb_true = 0

        for i in range (N):

            situation = self.tirage()
            compatible = True
            for nom in observation :
                if situation[nom] != observation[nom]:
                    compatible = False

            if compatible:       
                nb_tirage_garde += 1
                if situation[requete]:
                    nb_true += 1

        if nb_tirage_garde == 0:
            raise ValueError("aucun tirage compatible")
        else:
            return {True: nb_true / nb_tirage_garde, False: 1 - nb_true / nb_tirage_garde}

    def tirer_une_variable(self, nom, situation):
        # retire la variable nom sachant la valeur de toutes les autres
        situation[nom] = True
        p_vrai = self.proba_situation(situation)
        situation[nom] = False
        p_faux = self.proba_situation(situation)

        somme = p_vrai + p_faux
        if somme == 0:
            raise ValueError("situation impossible dans ce réseau")
        situation[nom] = random.random() < p_vrai / somme

    def gibbs(self, requete, observations, n_tours, chauffe):
        # situation de départ : un tirage, puis on impose les observations
        situation = self.tirage()
        for nom in observations:
            situation[nom] = observations[nom]

        # variables qu'on a le droit de modifier
        libres = []
        for nom in self.noms:
            if nom not in observations:
                libres.append(nom)

        nb_comptes = 0
        nb_true = 0
        for tour in range(n_tours):
            for nom in libres:
                self.tirer_une_variable(nom, situation)

            if tour >= chauffe:
                nb_comptes += 1
                if situation[requete]:
                    nb_true += 1

        if nb_comptes == 0:
            raise ValueError("la chauffe doit être plus petite que n_tours")
        return {True: nb_true / nb_comptes, False: 1 - nb_true / nb_comptes}

    def generer_donnees(self, N):
        # N patients synthétiques : chacun est un tirage du réseau
        donnees = []
        for i in range(N):
            donnees.append(self.tirage())
        return donnees

    def apprendre(self, donnees, alpha=0):
        # retrouve les tables du réseau en comptant dans les données
        # alpha = lissage de Laplace (0 : pas de lissage)
        tables = {}
        for nom in self.noms:
            parents = self.parents[nom]
            table = {}
            for valeurs_parents in product([True, False], repeat=len(parents)):
                nb_cas = 0    # patients qui ont cette combinaison de parents
                nb_vrai = 0   # parmi eux, ceux pour qui la variable est vraie
                for patient in donnees:
                    if tuple(patient[p] for p in parents) == valeurs_parents:
                        nb_cas += 1
                        if patient[nom]:
                            nb_vrai += 1

                if nb_cas + 2 * alpha == 0:
                    raise ValueError(f"aucun patient avec {parents} = {valeurs_parents}, utiliser alpha > 0")
                table[valeurs_parents] = (nb_vrai + alpha) / (nb_cas + 2 * alpha)
            tables[nom] = table
        return tables


def enregistrer_csv(donnees, chemin):
    # une colonne par variable, une ligne par patient (1 = vrai, 0 = faux)
    noms = list(donnees[0].keys())
    with open(chemin, "w", newline="") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(noms)
        for patient in donnees:
            ecrivain.writerow([int(patient[nom]) for nom in noms])


def lire_csv(chemin):
    donnees = []
    with open(chemin, newline="") as fichier:
        lecteur = csv.reader(fichier)
        noms = next(lecteur)
        for ligne in lecteur:
            patient = {}
            for nom, valeur in zip(noms, ligne):
                patient[nom] = (valeur == "1")
            donnees.append(patient)
    return donnees
