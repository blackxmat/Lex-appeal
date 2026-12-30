#!/usr/bin/env python3
"""Régénère plugin/ à partir de lex-appeal/ (le skill) et de commands/.

Seuls les fichiers suivis par git sont copiés : les documents personnels
(methode-fac.md, etc.) ne peuvent pas partir dans le plugin publié.
"""
import pathlib
import re
import shutil
import subprocess

RACINE = pathlib.Path(__file__).resolve().parent.parent
SKILLS = RACINE / "plugin" / "skills"
REPLI = ("Si rien n'est écrit après la commande, pars du fichier ou du texte joint "
         "à la conversation ; sinon demande-le-moi.")


def fichiers_attendus():
    """Retourne {chemin relatif à plugin/skills: contenu en octets}."""
    suivis = subprocess.run(["git", "ls-files", "-z", "lex-appeal"], cwd=RACINE,
                            check=True, capture_output=True, text=True).stdout
    attendus = {f: (RACINE / f).read_bytes()
                for f in suivis.split("\0")
                if f and not f.startswith("lex-appeal/evals/")}
    commandes = sorted((RACINE / "commands").glob("lex-*.md"))
    noms = [c.stem[len("lex-"):] for c in commandes]
    motif = re.compile(r"/lex-(%s)\b" % "|".join(noms))
    for nom, commande in zip(noms, commandes):
        _, entete, corps = commande.read_text(encoding="utf-8").split("---\n", 2)
        description = re.search(r"^description: (.*)$", entete, re.M).group(1)
        description += f". Uniquement quand l'étudiant choisit ou tape /lex:lex-{nom}."
        corps = motif.sub(r"/lex:lex-\1", corps).rstrip("\n")
        if "$ARGUMENTS" in corps:
            corps += "\n\n" + REPLI
        attendus[f"lex-{nom}/SKILL.md"] = (
            f"---\nname: lex-{nom}\ndescription: \"{description}\"\n---\n{corps}\n"
        ).encode("utf-8")
    return attendus


def main():
    attendus = fichiers_attendus()
    shutil.rmtree(SKILLS, ignore_errors=True)
    for chemin, contenu in attendus.items():
        cible = SKILLS / chemin
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_bytes(contenu)
    print(f"{len(attendus)} fichiers écrits dans plugin/skills/")


if __name__ == "__main__":
    main()
