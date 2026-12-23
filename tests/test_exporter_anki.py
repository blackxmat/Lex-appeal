import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lex-appeal", "scripts"))
from exporter_anki import to_anki  # noqa: E402


class AnkiTest(unittest.TestCase):
    def test_header_and_one_line_per_notion(self):
        text = to_anki([{"terme": "Résolution", "definition": "Anéantissement du contrat.",
                         "source": "art. 1224 C. civ."}])
        lines = text.splitlines()
        self.assertEqual(lines[:2], ["#separator:tab", "#html:true"])
        self.assertEqual(lines[2], "Résolution\tAnéantissement du contrat.<br><i>art. 1224 C. civ.</i>")

    def test_escapes_tabs_newlines_and_html(self):
        line = to_anki([{"terme": "A <B>", "definition": "un\tdeux\ntrois & quatre"}]).splitlines()[2]
        self.assertEqual(line, "A &lt;B&gt;\tun deux<br>trois &amp; quatre")

    def test_term_is_not_read_as_a_comment_and_duplicates_are_dropped(self):
        card = {"terme": "#MeToo", "definition": "x"}
        lines = to_anki([card, card]).splitlines()
        self.assertEqual(lines[2:], ["&#35;MeToo\tx"])

    def test_missing_term_or_definition_is_refused(self):
        with self.assertRaises(ValueError):
            to_anki([{"terme": "Dol", "definition": " "}])


if __name__ == "__main__":
    unittest.main()
