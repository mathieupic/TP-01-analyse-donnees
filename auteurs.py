"""Exercice 1 bis - Seize auteurs (approfondissement).

Trois résultats à partir de 30 citations par auteur :

1. l'ensemble des mots communs à tous les auteurs.
2. le classement décroissant des auteurs par nombre d'emplois de « the ».
3. ce classement écrit dans ``classement_the.csv``.

Exécution depuis le dossier du TP : ``python auteurs.py``.
"""

import csv
from collections import Counter

from citations import (classer_par_frequence,
                       decouper_en_mots, recuperer_citations)

AUTEURS = (
    "Edgar Allan Poe", "Victor Hugo",
    "Gustave Flaubert", "Ernest Hemingway",
    "Agatha Christie", "Friedrich Nietzsche",
    "Arthur Schopenhauer", "Simone De Beauvoir",
    "Guy De Maupassant", "Voltaire",
    "Emile Zola", "Georges Orwell",
    "Frank Herbert", "Isaac Asimov",
    "Tolkien", "William Shakespeare",
)
NB_CITATIONS = 30
MOT_CIBLE = "the"
FICHIER_CLASSEMENT = "classement_the.csv"
COLONNES_CLASSEMENT = ("auteur", f"nombre d'occurrences du mot '{MOT_CIBLE}'")


def lister_mots(citations):
    """Liste tous les mots des citations.

    Args:
        citations: liste de dictionnaires aux clés ``quote``, ``book`` et
            ``author``.

    Returns:
        La liste de tous les mots, en minuscules, avec répétitions.
    """
    return [mot for citation in citations
                for mot in decouper_en_mots(citation["quote"])]


def mots_communs(mots_par_auteur):
    """Détermine les mots présents chez TOUS les auteurs.

    Args:
        mots_par_auteur: dictionnaire ``{auteur: liste de mots}``.

    Returns:
        Un ``set`` : l'intersection des vocabulaires. Il est vide si aucun
        auteur n'est fourni.
    """
    return set.intersection(*map(set, mots_par_auteur.values())) if mots_par_auteur else set()


def classer_auteurs_par_mot(mots_par_auteur, mot):
    """Classe les auteurs par nombre d'occurrences de ``mot``, décroissant.

    Args:
        mots_par_auteur: dictionnaire ``{auteur: liste de mots}``.
        mot: mot recherché, en minuscules.

    Returns:
        Une liste de tuples ``(auteur, occurrences)``. Un auteur qui n'emploie
        jamais le mot y figure avec 0.
    """
    return classer_par_frequence({auteur: Counter(mots).get(mot, 0)
                                 for auteur, mots in mots_par_auteur.items()},
                                 seuil_minimum=0)


def ecrire_classement(classement, chemin=FICHIER_CLASSEMENT):
    """Écrit le classement dans un CSV à deux colonnes.

    Args:
        classement: liste de tuples ``(auteur, occurrences)``.
        chemin: chemin du fichier CSV à écrire.

    Returns:
        None : le résultat est écrit dans le fichier ``chemin``.
    """
    with open(chemin, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(COLONNES_CLASSEMENT)
        ecrivain.writerows(classement)


def main():

    print("==================================================")
    print("Exercice 1 bis - Seize auteurs (approfondissement)")
    print("==================================================\n")

    """Enchaîne les trois questions de l'approfondissement."""
    mots_par_auteur = {auteur: lister_mots(recuperer_citations(auteur, NB_CITATIONS))
                       for auteur in AUTEURS}

    communs = mots_communs(mots_par_auteur)
    print("Question 1 : Générez l'ensemble des mots communs à tous ces auteurs. Exemple : si « concombre » apparaît dans une citation de Victor Hugo, il ne figure dans ce set que s'il apparaît aussi chez TOUS les autres auteurs")
    print(f"{len(communs)} mots communs aux {len(AUTEURS)} auteurs :")
    print(", ".join(sorted(communs)) or "(aucun)")
    print("\n")

    classement = classer_auteurs_par_mot(mots_par_auteur, MOT_CIBLE)
    print("Question 2 : Établissez le classement décroissant des auteurs par le nombre de fois qu'ils utilisent le mot « the » dans leurs 30 citations, en affichant l'auteur et le nombre.")
    print(f"Emplois de « {MOT_CIBLE} » par auteur :")
    for auteur, nombre in classement:
        print(f"  {auteur:<22} {nombre:>3}")
    print("\n")

    print("Question 3 : Écrivez ce classement dans un fichier classement_the.csv portant exactement deux colonnes : auteur et nombre d'occurrences du mot 'the'.")
    ecrire_classement(classement)
    print(f"Classement écrit dans {FICHIER_CLASSEMENT}.")


if __name__ == "__main__":
    main()
