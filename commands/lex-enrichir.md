---
description: Lex Appeal · Enrichir les notes du prof (ajouts sourcés, texte original intact)
argument-hint: <fichier de notes> [consignes]
---

Utilise le skill **lex-appeal** en **Mode 1 : Enrichir** sur : $ARGUMENTS

- Ne modifie aucun mot du texte du professeur ; tout ajout va dans un bloc `<!-- ajout:debut -->` … `<!-- ajout:fin -->`.
- Enregistre le résultat dans un nouveau fichier `<nom>_enrichi.md` à côté de l'original, puis lance `scripts/verifier_ajouts.py` et donne-moi le résultat.
- Si aucun fichier n'est indiqué, demande-moi lequel.
