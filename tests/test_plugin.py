import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import generer_plugin  # noqa: E402


class PluginAJour(unittest.TestCase):
    def test_plugin_identique_aux_sources(self):
        dossier = generer_plugin.SKILLS
        presents = {f.relative_to(dossier).as_posix(): f.read_bytes()
                    for f in dossier.rglob("*")
                    if f.is_file() and "__pycache__" not in f.parts}
        self.assertEqual(presents, generer_plugin.fichiers_attendus(),
                         "lancer : python3 scripts/generer_plugin.py")

    def test_aucun_document_personnel(self):
        self.assertFalse(list(generer_plugin.SKILLS.rglob("methode-fac.md")))


if __name__ == "__main__":
    unittest.main()
