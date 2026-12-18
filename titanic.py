"""Exercice 2 - Le Titanic, avec le seul module ``csv``.

Affiche le nombre de passagers retenus, puis répond à trois questions :

1. l'âge moyen des passagers dont l'âge est connu.
2. le pourcentage de survie par classe.
3. le canot de sauvetage qui a recueilli le plus de passagers.

Exécution depuis le dossier du TP : ``python titanic.py``.

Données sales (canots) : dix lignes portent deux canots dans la même case
(« 13 15 », « 5 7 », « C D »...). Compter la case telle qu'elle est écrite
range « 13 15 » dans un canot à part, qui n'est ni le 13 ni le 15 : le canot
13 n'y gagne rien. Découper la case sur les espaces attribue au contraire ce
passager à chacun des deux canots, donc le total du canot 13 augmente (et un
passager est compté deux fois). Les deux décomptes diffèrent parce qu'ils ne
mesurent pas la même chose : des cases, ou des passages dans un canot.
On rend à la question 3 le décompte de la case telle qu'écrite, comme
demandé : il reproduit l'attendu (canot 13, 39 passagers).
"""

import csv
import math

FICHIER = "data/titanic_survival.csv"


def lire_passagers(chemin=FICHIER):
    """Lit le CSV et rend les passagers, sans les lignes vides.

    Une ligne est écartée si sa classe est vide : le fichier se termine par
    une ligne sans aucune valeur, qui n'est pas un passager.

    Returns:
        Une liste de dictionnaires, un par passager (toutes valeurs en texte).
    """
    with open(chemin, encoding="utf-8", newline="") as fichier:
        return [ligne for ligne in csv.DictReader(fichier) if ligne["pclass"].strip()]


def age_moyen(passagers):
    """Rend l'âge moyen des passagers dont l'âge est connu, ou None si aucun."""
    ages = [float(p["age"]) for p in passagers if p["age"].strip()]
    return sum(ages) / len(ages) if ages else None


def pourcentage_survie_par_classe(passagers):
    """Rend ``{classe: pourcentage de survivants}``, classes triées.

    Args:
        passagers: liste de dictionnaires issus de ``lire_passagers``.
    """
    effectifs = {}
    survivants = {}
    for passager in passagers:
        classe = passager["pclass"]
        effectifs[classe] = effectifs.get(classe, 0) + 1
        survivants[classe] = survivants.get(classe, 0) + int(passager["survived"])
    return {classe: 100 * survivants[classe] / effectifs[classe]
            for classe in sorted(effectifs)}


def compter_canots(passagers, decouper=False):
    """Compte les passagers par canot, pour ceux qui en ont eu un.

    Args:
        passagers: liste de dictionnaires issus de ``lire_passagers``.
        decouper: si vrai, une case « 13 15 » compte pour 13 et pour 15 ;
            sinon la valeur est comptée telle qu'écrite dans le fichier.

    Returns:
        Un dictionnaire ``{canot: nombre de passagers}``.
    """
    compteur = {}
    for passager in passagers:
        case = passager["boat"].strip()
        for canot in (case.split() if decouper else [case]):
            if canot:
                compteur[canot] = compteur.get(canot, 0) + 1
    return compteur


def canot_le_plus_utilise(compteur):
    """Rend ``(canot, nombre)`` pour le canot le plus fréquent."""
    return max(compteur.items(), key=lambda couple: couple[1])


def main():
    print("================================================")
    print("Exercice 2 - Le Titanic, avec le seul module csv")
    print("================================================\n")

    """Affiche le nombre de passagers retenus puis les trois réponses."""
    passagers = lire_passagers()
    print("Question 1 : Quelle est l'âge moyen des passagers dont l'âge est connu ? (ordre de grandeur attendu : ~30 ans)")
    print(f"Passagers retenus : {len(passagers)}")
    moyenne = age_moyen(passagers)
    age_moyen_arrondi_superieur = math.ceil(moyenne)
    annees, mois = divmod(math.ceil(moyenne * 12), 12)
    print(f"Âge moyen (âge connu) : {age_moyen_arrondi_superieur} ans "
          f"({annees} ans et {mois} mois)")
    print("\n")

    print("Question 2 : Quel est le pourcentage de survie par classe de passager ? (~62 % en première, ~43 % en deuxième, ~26 % en troisième)")
    print("Survie par classe :")
    for classe, taux in pourcentage_survie_par_classe(passagers).items():
        taux_arrondi_superieur = math.ceil(taux)
        print(f"   classe {classe} : {taux_arrondi_superieur} % ({taux:.1f} %)")
    print("\n")

    canot, nombre = canot_le_plus_utilise(compter_canots(passagers))
    print("Question 3 : Quel canot de sauvetage a recueilli le plus de passagers, et combien ? (le canot « 13 », avec 39 passagers) Comptez la valeur du champ boat telle qu'elle est écrite dans le fichier.")
    print(f"Canot le plus utilisé : « {canot} » avec {nombre} passagers")
    canot_decoupe, nombre_decoupe = canot_le_plus_utilise(
        compter_canots(passagers, decouper=True))
    print(f"   (cases découpées : « {canot_decoupe} » avec {nombre_decoupe},"
          " décompte non retenu)")


if __name__ == "__main__":
    main()
