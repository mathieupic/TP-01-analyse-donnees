import csv
import tempfile
import unittest
from pathlib import Path

import auteurs


class TestAuteurs(unittest.TestCase):
    def test_lister_mots(self):
        citations = [
            {"quote": "The Raven, nevermore!", "book": "B1", "author": "A1"},
            {"quote": "A dream within a dream", "book": "B2", "author": "A1"},
        ]
        self.assertEqual(
            auteurs.lister_mots(citations),
            ["the", "raven", "nevermore", "a", "dream", "within", "a", "dream"],
        )

    def test_mots_communs_retourne_intersection(self):
        mots_par_auteur = {
            "A": ["the", "cat", "black"],
            "B": ["the", "dog", "black", "black"],
            "C": ["black", "the"],
        }
        self.assertEqual(auteurs.mots_communs(mots_par_auteur), {"the", "black"})

    def test_mots_communs_sur_entree_vide(self):
        self.assertEqual(auteurs.mots_communs({}), set())

    def test_classer_auteurs_par_mot_inclut_les_zeros(self):
        mots_par_auteur = {"A": ["the", "the"], "B": ["the"], "C": ["un"]}
        self.assertEqual(
            auteurs.classer_auteurs_par_mot(mots_par_auteur, "the"),
            [("A", 2), ("B", 1), ("C", 0)],
        )

    def test_ecrire_classement_csv(self):
        classement = [("A", 3), ("B", 1), ("C", 0)]
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "classement.csv"
            auteurs.ecrire_classement(classement, chemin=str(chemin))
            with open(chemin, encoding="utf-8", newline="") as fichier:
                lignes = list(csv.reader(fichier))

        self.assertEqual(lignes[0], list(auteurs.COLONNES_CLASSEMENT))
        self.assertEqual(lignes[1:], [["A", "3"], ["B", "1"], ["C", "0"]])


if __name__ == "__main__":
    unittest.main()
