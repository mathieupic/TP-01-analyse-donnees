import csv
import tempfile
import unittest
from pathlib import Path

import titanic


def passager(pclass="3", survived="0", age="", boat=""):
    return {"pclass": pclass, "survived": survived, "age": age, "boat": boat}


class TestTitanic(unittest.TestCase):
    def test_lire_passagers_ignore_ligne_vide(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "mini_titanic.csv"
            with open(chemin, "w", encoding="utf-8", newline="") as fichier:
                ecrivain = csv.writer(fichier)
                ecrivain.writerow(["pclass", "survived", "age", "boat"])
                ecrivain.writerow(["1", "1", "30", "2"])
                ecrivain.writerow(["", "", "", ""])
                ecrivain.writerow(["3", "0", "20", ""])

            passagers = titanic.lire_passagers(str(chemin))

        self.assertEqual(len(passagers), 2)
        self.assertEqual(passagers[0]["pclass"], "1")
        self.assertEqual(passagers[1]["pclass"], "3")

    def test_age_moyen_ignore_ages_vides(self):
        self.assertEqual(
            titanic.age_moyen([passager(age="20"), passager(age=""), passager(age="40")]),
            30.0,
        )

    def test_age_moyen_retourne_none_si_aucun_age(self):
        self.assertIsNone(titanic.age_moyen([passager(), passager(age=" ")]))

    def test_pourcentage_survie_par_classe(self):
        passagers = [
            passager("1", "1"),
            passager("1", "0"),
            passager("2", "0"),
            passager("2", "1"),
            passager("2", "1"),
        ]
        self.assertEqual(
            titanic.pourcentage_survie_par_classe(passagers),
            {"1": 50.0, "2": 200.0 / 3.0},
        )

    def test_compter_canots_mode_normal(self):
        passagers = [passager(boat="13"), passager(boat="13 15"), passager(boat="")]
        self.assertEqual(titanic.compter_canots(passagers), {"13": 1, "13 15": 1})

    def test_compter_canots_mode_decoupe(self):
        passagers = [passager(boat="13"), passager(boat="13 15"), passager(boat="")]
        self.assertEqual(titanic.compter_canots(passagers, decouper=True), {"13": 2, "15": 1})

    def test_canot_le_plus_utilise(self):
        self.assertEqual(titanic.canot_le_plus_utilise({"A": 1, "B": 4}), ("B", 4))


if __name__ == "__main__":
    unittest.main()
