#!/usr/bin/env python3
"""Vérifie que le texte du professeur n'a pas été modifié.

Usage :
    python3 verifier_ajouts.py notes_originales.md notes_enrichies.md

Le script retire du fichier enrichi tous les blocs
    <!-- ajout:debut --> ... <!-- ajout:fin -->
puis compare le reste au fichier original, ligne par ligne.
Seules les lignes vides sont ignorées (celles ajoutées autour des blocs).
Tout autre écart (mot, ponctuation, espace, ordre) est signalé.

Code de sortie : 0 si le texte original est intact, 1 sinon, 2 si erreur d'usage.
"""
import difflib
import re
import sys

BLOCK = re.compile(r"<!--\s*ajout:debut\s*-->.*?<!--\s*ajout:fin\s*-->", re.DOTALL)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def significant_lines(text):
    """Lines that carry text, with trailing spaces removed."""
    return [line.rstrip() for line in text.split("\n") if line.strip()]


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    original = read(argv[1])
    enriched = read(argv[2])

    opened = len(re.findall(r"<!--\s*ajout:debut\s*-->", enriched))
    closed = len(re.findall(r"<!--\s*ajout:fin\s*-->", enriched))
    if opened != closed:
        print(f"ERREUR : {opened} marqueur(s) ajout:debut pour {closed} ajout:fin. "
              "Chaque bloc doit être fermé.")
        return 1

    stripped = BLOCK.sub("", enriched)
    if "ajout:debut" in stripped or "ajout:fin" in stripped:
        print("ERREUR : marqueur d'ajout mal placé ou imbriqué.")
        return 1

    a = significant_lines(original)
    b = significant_lines(stripped)
    if a == b:
        print(f"OK : le texte original est intact ({len(a)} lignes). {opened} ajout(s) détecté(s).")
        return 0

    print("DIFFÉRENCE : le texte du professeur a été modifié hors des blocs d'ajout.\n")
    for line in difflib.unified_diff(a, b, fromfile="original", tofile="enrichi (sans ajouts)", lineterm="", n=1):
        print(line)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
