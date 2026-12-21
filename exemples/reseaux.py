# Les réseaux utilisés dans le projet, définis une seule fois.
# Chaque fonction renvoie un réseau neuf, prêt à être utilisé.

from classe_reseau import Reseau


def reseau_alarme():
    # C = cambriolage, S = séisme, A = alarme
    alarme = Reseau()
    alarme.ajouter_variable("C", [], {(): 0.001})
    alarme.ajouter_variable("S", [], {(): 0.002})
    alarme.ajouter_variable("A", ["C", "S"], {(True, True): 0.95, (True, False): 0.94,
                                              (False, True): 0.29, (False, False): 0.001})
    return alarme


def reseau_trajet():
    # P = pluie, B = bouchons, R = retard
    trajet = Reseau()
    trajet.ajouter_variable("P", [], {(): 0.3})
    trajet.ajouter_variable("B", ["P"], {(True,): 0.8, (False,): 0.4})
    trajet.ajouter_variable("R", ["B"], {(True,): 0.5, (False,): 0.1})
    return trajet


def reseau_grippe():
    # G = grippe, L = allergie, F = fièvre, T = toux
    grippe = Reseau()
    grippe.ajouter_variable("G", [], {(): 0.1})
    grippe.ajouter_variable("L", [], {(): 0.2})
    grippe.ajouter_variable("F", ["G"], {(True,): 0.8, (False,): 0.05})
    grippe.ajouter_variable("T", ["G", "L"], {(True, True): 0.9, (True, False): 0.8,
                                              (False, True): 0.6, (False, False): 0.05})
    return grippe


def reseau_maternite():
    # A = âge >= 35, U = utérus cicatriciel, H = hypertension,
    # D = diabète, M = macrosomie, C = césarienne
    maternite = Reseau()
    maternite.ajouter_variable("A", [], {(): 0.25})
    maternite.ajouter_variable("U", [], {(): 0.12})
    maternite.ajouter_variable("H", ["A"], {(True,): 0.10, (False,): 0.05})
    maternite.ajouter_variable("D", ["A"], {(True,): 0.20, (False,): 0.10})
    maternite.ajouter_variable("M", ["D"], {(True,): 0.20, (False,): 0.07})
    maternite.ajouter_variable("C", ["H", "M", "U"], {
        (True, True, True): 0.90,   (True, True, False): 0.70,
        (True, False, True): 0.80,  (True, False, False): 0.55,
        (False, True, True): 0.70,  (False, True, False): 0.35,
        (False, False, True): 0.50, (False, False, False): 0.12})
    return maternite
