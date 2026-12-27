"""Exercice 1 - Trente citations d'Edgar Allan Poe.

Deux inventaires sont dressés à partir des citations récupérées :

1. les titres de livres, classés par fréquence décroissante.
2. les mots, classés par fréquence décroissante, sans ceux présents
   moins de ``SEUIL_MOTS`` fois.

Ce module sert aussi de boîte à outils à ``auteurs.py`` : tout ce qui
n'est pas ``main`` peut être importé sans rien exécuter.

Exécution depuis le dossier du TP : ``python citations.py``.
"""

import os
import sys
from collections import Counter
from pathlib import Path

DOSSIER_HORS_LIGNE = Path(__file__).resolve().parent / "citations-hors-ligne"
AUTEUR = "Edgar Allan Poe"
NB_CITATIONS = 30
SEUIL_MOTS = 5


def recuperer_citations(auteur, nombre=NB_CITATIONS):
    """Rend au plus ``nombre`` citations de ``auteur``.

    Le paquet en ligne ``quote`` est essayé d'abord. S'il n'est pas installé,
    si le réseau est inaccessible ou s'il ne renvoie rien (``None``), on
    bascule sur le corpus hors-ligne ``quote_offline``.

    Args:
        auteur: nom complet de l'auteur, par exemple "Edgar Allan Poe".
        nombre: nombre maximal de citations demandées.

    Returns:
        Une liste de dictionnaires aux clés ``quote``, ``book`` et ``author``.
    """
    citations = None
    try:
        import certifi
        from quote import quote

        os.environ["SSL_CERT_FILE"] = certifi.where()
        citations = quote(auteur, limit=nombre)
    except (ImportError, OSError):
        pass

    if citations is None:
        sys.path.insert(0, str(DOSSIER_HORS_LIGNE))
        from quote_offline import quote

        citations = quote(auteur, limit=nombre)
    return citations


def decouper_en_mots(texte):
    """Découpe un texte en mots en minuscules, sans ponctuation.

    Seuls les lettres, chiffres et ``_`` sont conservés ; tout autre
    caractère sert de séparateur.

    Args:
        texte: texte à découper.

    Returns:
        La liste des mots de ``texte``, en minuscules, avec répétitions.
    """
    return "".join(c if c.isalnum() or c == "_" else " "
                     for c in texte.lower()).split()


def classer_par_frequence(compteur, seuil_minimum=1):
    """Trie un compteur par fréquence décroissante, en appliquant un seuil.

    Les égalités sont départagées par ordre alphabétique, pour que le
    résultat soit identique d'une exécution à l'autre.

    Args:
        compteur: compteur ``Counter`` des occurrences.
        seuil_minimum: les éléments présents moins de fois sont écartés.

    Returns:
        Une liste de tuples ``(élément, occurrences)``, décroissante.
    """
    return sorted(((element, nombre) for element, nombre in compteur.items()
                  if nombre >= seuil_minimum),
                  key=lambda couple: (-couple[1], couple[0]))


def inventorier_titres(citations):
    """Classe les titres de livres par fréquence décroissante.

    Les citations sans livre d'origine (champ vide) sont ignorées.

    Args:
        citations: liste de dictionnaires aux clés ``quote``, ``book`` et
            ``author``.

    Returns:
        Une liste de tuples ``(titre en minuscules, occurrences)``,
        décroissante.
    """
    return classer_par_frequence(Counter(titre for titre in (citation["book"].lower().strip()
                                               for citation in citations)
                                               if titre))


def inventorier_mots(citations, seuil_minimum=SEUIL_MOTS):
    """Classe les mots des citations par fréquence décroissante.

    Les mots présents moins de ``seuil_minimum`` fois ne sont pas rendus.

    Args:
        citations: liste de dictionnaires aux clés ``quote``, ``book`` et
            ``author``.
        seuil_minimum: nombre minimal d'occurrences pour qu'un mot soit
            retenu.

    Returns:
        Une liste de tuples ``(mot, occurrences)``, décroissante.
    """
    return classer_par_frequence(Counter(mot for citation in citations
                                             for mot in decouper_en_mots(citation["quote"])),
                                         seuil_minimum)


def afficher_inventaire(titre, inventaire):
    """Affiche un inventaire sur deux colonnes alignées.

    Args:
        titre: intitulé affiché avant l'inventaire.
        inventaire: liste de tuples ``(élément, occurrences)``.

    Returns:
        None : le résultat est écrit sur la sortie standard.
    """
    print(f"\n{titre}")
    for element, nombre in inventaire:
        print(f"  {element:<50} {nombre:>3}")
    print("\n")


def main():

    print("=========================================")
    print("Exercice 1 - Trente citations d'un auteur")
    print("=========================================")

    """Récupère les citations puis affiche les deux inventaires."""
    citations = recuperer_citations(AUTEUR)
    print(f"{len(citations)} citations de {AUTEUR} récupérées.\n")

    print("Question 1 : Dressez l'inventaire des titres de livres classés par fréquence d'apparition dans le résultat, en ordre décroissant.")
    afficher_inventaire("Livres par fréquence décroissante :",
                        inventorier_titres(citations))

    print(f"Question 2 : Dressez l'inventaire des mots classés par ordre décroissant de présence dans ces citations. N'affichez pas les mots présents moins de {SEUIL_MOTS} fois.")
    afficher_inventaire(f"Mots présents au moins {SEUIL_MOTS} fois :",
                        inventorier_mots(citations))


if __name__ == "__main__":
    main()
