"""python3 -m unittest discover tests"""
import datetime
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lex-appeal", "scripts"))
from reperer_references import find_references, plan_requests  # noqa: E402

TODAY = datetime.date(2026, 12, 22)


def scan(text):
    return find_references(text, TODAY)


def labels(text):
    return [label for _, _, label, _ in scan(text)]


def notes(text):
    return " ".join(n for _, _, _, found in scan(text) for n in found)


class ArticlesTest(unittest.TestCase):
    def test_list_shares_the_code(self):
        self.assertEqual(
            labels("Les articles 1103, 1104 et 1193 du Code civil."),
            ["art. 1103, Code civil", "art. 1104, Code civil", "art. 1193, Code civil"])

    def test_regulatory_spellings(self):
        self.assertEqual(labels("L'art. R. * 442-1 C. urb."),
                         ["art. R*442-1, Code de l'urbanisme"])
        self.assertIn("R442-1, R*442-1", notes("R. 442-1 du code de l'urbanisme"))

    def test_reassigned_civil_code_number(self):
        self.assertIn("1382 → 1240", notes("art. 1382 C. civ."))
        self.assertNotIn("réattribué", notes("art. 1382 du Code de commerce"))

    def test_constitution_is_not_a_code(self):
        self.assertEqual(labels("art. 16 bis, alinéa 2, de la Constitution"),
                         ["art. 16 bis (Constitution)"])

    def test_first_paragraph_keeps_the_code(self):
        self.assertEqual(labels("l'article 1384 alinéa 1er du Code civil"),
                         ["art. 1384, Code civil"])

    def test_wrapped_line_keeps_line_number(self):
        found = scan("Titre\n\nSelon l'article\n1240 du Code civil.")
        self.assertEqual(found[0][:3], (3, "article", "art. 1240, Code civil"))


class DatesTest(unittest.TestCase):
    def test_impossible_and_future_dates(self):
        self.assertIn("date impossible", notes("Cass. civ. 1re, 31 avril 2019, n° 18-12.345"))
        self.assertIn("dans le futur", notes("CE 3 févr. 2030, n° 108243"))

    def test_number_and_year_disagree(self):
        self.assertIn("indique 2018", notes("loi n° 2018-287 du 20 avril 2017"))
        self.assertEqual(notes("loi n° 78-17 du 6 janvier 1978"), "")
        self.assertIn("enregistré en 2019", notes("Cass. com., 4 mars 2015, n° 19-10.000"))
        self.assertIn("pas de QPC", notes("décision n° 2008-1 QPC du 5 mai 2008"))


class CasesTest(unittest.TestCase):
    def test_courts(self):
        text = ("Cass. civ., 16 juin 1896 ; CE, Ass., 20 oct. 1989, Nicolo, n° 108243 ; "
                "Cons. const., 16 juill. 1971, n° 71-44 DC.")
        self.assertEqual([kind for _, kind, _, _ in scan(text)],
                         ["arrêt judiciaire", "arrêt administratif",
                          "décision constitutionnelle"])

    def test_citation_stops_at_end_of_sentence(self):
        self.assertEqual(labels("CE plus loin, sans rien. Le pourvoi 20-10.001."),
                         ["pourvoi n° 20-10.001"])


def plan(text):
    return plan_requests(scan(text))


class RequestPlanTest(unittest.TestCase):
    def test_one_call_per_code_without_duplicates(self):
        calls = plan("Art. 1103 C. civ., art. 1104 C. civ., puis l'art. 1103 du Code civil. "
                     "Art. 278 CGI.")
        self.assertEqual(len(calls), 2)
        self.assertIn('search="1103 1104", code_name="Code civil"', calls[0])
        self.assertIn('search="278", code_name="Code général des impôts"', calls[1])

    def test_adds_new_numbers_of_reassigned_articles(self):
        calls = plan("art. 1382 C. civ. et art. 1184 C. civ.")
        self.assertIn('search="1382 1240 1184 1224 1225 1226 1227 1228 1229 1230"', calls[0])

    def test_splits_above_ten_numbers(self):
        calls = plan("articles " + ", ".join(str(n) for n in range(2001, 2013)) + " du Code civil")
        self.assertEqual(len(calls), 2)
        self.assertIn('search="2011 2012"', calls[1])

    def test_all_pourvois_in_one_call(self):
        calls = plan("Cass. com., 3 nov. 1992, n° 90-18.547 ; Cass. civ. 1re, 13 oct. 1998, "
                     "n° 96-21.485.")
        self.assertEqual(len(calls), 1)
        self.assertIn('search="90-18.547 96-21.485", champ="NUM_AFFAIRE"', calls[0])

    def test_constitution_is_not_sent_to_openlegi(self):
        calls = plan("L'article 34 de la Constitution.")
        self.assertEqual(len(calls), 1)
        self.assertTrue(calls[0].startswith("hors OpenLegi"))


if __name__ == "__main__":
    unittest.main()
