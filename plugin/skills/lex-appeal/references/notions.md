# Mode 6: Notions clés (terms, principles, concepts to revise)

Goal: a list the student can learn for the exam, where every entry uses the **original vocabulary** of the course and of the official texts, with the **exact definitions**.

## 1. What to extract

Go through the course in order and pick out:

- **Termes techniques**: every term the course defines or uses as a term of art (nullité relative, résolution, acte administratif unilatéral…).
- **Grands principes**: principles and adages (force obligatoire du contrat, *pacta sunt servanda*, principe de légalité, non-rétroactivité, *nemo auditur*…), with their legal basis.
- **Grands concepts**: the structuring notions of the chapter (hiérarchie des normes, responsabilité du fait d'autrui, séparation des pouvoirs…).

Prioritise: what the professor defined, then what appears in headings, then what comes up several times. Skip everyday words.

## 2. For each entry

| Field | Content | Rule |
|---|---|---|
| **Terme** | The term exactly as written in the course | Never a synonym (Rule 2) |
| **Définition du cours** | The professor's definition, word for word, in quotes | If the course gives none, write « pas de définition dans le cours » |
| **Définition officielle** | The definition from an official source: the code article that defines it, Légifrance, vie-publique.fr, service-public.fr, BOFiP for tax | With its link and version date (Rule 3). If none was found: ❓ non vérifié |
| **Fondement** | The article(s) or leading arrêt(s) | Official source only |
| **Précisions** | Conditions, exceptions, regime, in a few lines | Keep the course's words |
| **À ne pas confondre avec** | Neighbouring terms and the difference (résolution ≠ résiliation) | |
| **Ancien / nouveau** | Former name or number if a reform changed it (cause → contenu, art. 1134 → 1103) | |

When the course definition and the official one differ, show both and explain the difference; never pick one silently. Verify the official definitions as in Mode 2 (`verificateurs.md`: one agent searches all the definitions at once).

## 3. Output

```markdown
# Notions clés : [chapitre]
Sources : cours de [prof/matière] · vérifié le JJ/MM/AAAA

## Grands principes
### Force obligatoire du contrat
- **Définition du cours** : « … »
- **Définition officielle** : art. 1103 C. civ. : « … » ([Légifrance](…), version en vigueur au …)
- **Fondement** : art. 1103 C. civ.
- **À ne pas confondre avec** : …

## Grands concepts
…

## Termes techniques
| Terme | Définition du cours | Définition officielle (source) | À ne pas confondre avec |
|---|---|---|---|
```

Order: principes, concepts, then termes (alphabetical or in course order, as the student prefers). Then offer:
- **flashcards** (recto: terme ; verso: définition du cours + source), as a table or as an Anki file (§4);
- a **quiz** on the notions (Mode 4).

## 4. Anki export

When the student asks for Anki cards (or « exporte en flashcards »): one card per notion of your list, recto the term as the course writes it, verso the course's definition word for word (the official one, labelled, if the course gives none; « ❓ non vérifié » stays visible), then the source.

**Outdated course rule** (your list marks it ⚠️): the student must not memorise it. Put the law in force in the `actuel` field: it is printed first, and the course wording follows, struck through and labelled « Dépassé ». The source is that of the current rule. Never an outdated rule first with the correction underneath.

With code execution, write the notions to a JSON file (`[{"terme": "…", "definition": "…", "source": "…"}]`, plus `"actuel": "…"` for an outdated rule) and run `python3 scripts/exporter_anki.py notions.json cartes-anki-CHAPITRE.txt`. Without it, write the file yourself: first two lines `#separator:tab` and `#html:true`, then one line per card, `terme<TAB>définition<br><i>source</i>`, no tab or line break inside a field, `&`, `<`, `>` escaped. Outdated rule: `<b>Droit actuel :</b> …<br>⚠️ Dépassé, dans ton cours : <s>…</s>`.

Give the path and the number of cards, and one line: « Dans Anki : Fichier → Importer, puis choisir ce fichier. » The cards contain the course: the file stays with the student, never published (SKILL.md, Rule 4).
