#!/usr/bin/env python3
"""Transforme des notions en fichier de cartes importable dans Anki.

Usage :
    python3 exporter_anki.py notions.json cartes-anki.txt

notions.json : [{"terme": "…", "definition": "…", "source": "…"}]  (source facultative)
Recto : le terme. Verso : la définition, puis la source en italique.
Dans Anki : Fichier → Importer → choisir cartes-anki.txt.
"""
import html
import json
import sys


def field(value):
    value = html.escape(value.strip().replace("\t", " "), quote=False)
    return "<br>".join(value.splitlines())


def to_anki(notions):
    lines = []
    for index, notion in enumerate(notions, 1):
        front = field(notion.get("terme") or "")
        back = field(notion.get("definition") or "")
        if not front or not back:
            raise ValueError(f"notion {index} : terme ou définition manquant")
        source = field(notion.get("source") or "")
        if source:
            back += f"<br><i>{source}</i>"
        # Une ligne qui commence par « # » serait lue comme un en-tête par Anki.
        if front.startswith("#"):
            front = "&#35;" + front[1:]
        lines.append(f"{front}\t{back}")
    return "\n".join(["#separator:tab", "#html:true", *dict.fromkeys(lines)]) + "\n"


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as handle:
            text = to_anki(json.load(handle))
        with open(argv[2], "x", encoding="utf-8") as handle:
            handle.write(text)
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print(f"ERREUR : {error}")
        return 2
    print(f"{len(text.splitlines()) - 2} carte(s) écrite(s) dans {argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
