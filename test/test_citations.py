import os
import sys
import types
import unittest
from unittest.mock import patch

import citations


class TestCitations(unittest.TestCase):
    def test_decouper_en_mots(self):
        texte = "The_raven, never-more! 1845."
        self.assertEqual(
            citations.decouper_en_mots(texte),
            ["the_raven", "never", "more", "1845"],
        )

    def test_classer_par_frequence_applique_seuil_et_tri_stable(self):
        compteur = {"beta": 2, "alpha": 2, "gamma": 1}
        self.assertEqual(
            citations.classer_par_frequence(compteur, seuil_minimum=2),
            [("alpha", 2), ("beta", 2)],
        )

    def test_inventorier_titres_ignore_les_vides_et_normalise(self):
        jeu = [
            {"quote": "Q1", "book": " Poems ", "author": "A"},
            {"quote": "Q2", "book": "poems", "author": "A"},
            {"quote": "Q3", "book": "", "author": "A"},
            {"quote": "Q4", "book": "Tales", "author": "A"},
        ]
        self.assertEqual(citations.inventorier_titres(jeu), [("poems", 2), ("tales", 1)])

    def test_inventorier_mots_applique_le_seuil(self):
        jeu = [
            {"quote": "Never more, never.", "book": "X", "author": "A"},
            {"quote": "More and more.", "book": "Y", "author": "A"},
        ]
        self.assertEqual(
            citations.inventorier_mots(jeu, seuil_minimum=2),
            [("more", 3), ("never", 2)],
        )

    def test_recuperer_citations_utilise_quote_en_ligne_si_disponible(self):
        certifi_mod = types.ModuleType("certifi")
        certifi_mod.where = lambda: "C:\\fake-cert.pem"

        appels = {}

        quote_mod = types.ModuleType("quote")

        def fake_quote(auteur, limit):
            appels["auteur"] = auteur
            appels["limit"] = limit
            return [{"quote": "q", "book": "b", "author": auteur}]

        quote_mod.quote = fake_quote

        with patch.dict(sys.modules, {"certifi": certifi_mod, "quote": quote_mod}, clear=False):
            resultat = citations.recuperer_citations("Auteur Test", nombre=7)

        self.assertEqual(appels, {"auteur": "Auteur Test", "limit": 7})
        self.assertEqual(resultat, [{"quote": "q", "book": "b", "author": "Auteur Test"}])
        self.assertEqual(os.environ.get("SSL_CERT_FILE"), "C:\\fake-cert.pem")

    def test_recuperer_citations_bascule_hors_ligne_si_erreur_reseau(self):
        certifi_mod = types.ModuleType("certifi")
        certifi_mod.where = lambda: "C:\\fake-cert.pem"

        quote_mod = types.ModuleType("quote")

        def failing_quote(auteur, limit):
            raise OSError("network down")

        quote_mod.quote = failing_quote

        quote_offline_mod = types.ModuleType("quote_offline")
        quote_offline_mod.quote = lambda auteur, limit: [
            {"quote": "offline", "book": "local", "author": auteur}
        ][:limit]

        with patch.dict(
            sys.modules,
            {"certifi": certifi_mod, "quote": quote_mod, "quote_offline": quote_offline_mod},
            clear=False,
        ):
            resultat = citations.recuperer_citations("Auteur Offline", nombre=1)

        self.assertEqual(
            resultat,
            [{"quote": "offline", "book": "local", "author": "Auteur Offline"}],
        )


if __name__ == "__main__":
    unittest.main()
