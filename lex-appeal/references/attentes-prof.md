# Real teacher expectations: graded copies and annales

Generic method is a fallback. What the student's own correctors actually wrote and rewarded is the best grading grid there is. This file explains how to turn the student's real material into that grid, and how to use it in Mode 5.

All the files below are **private, read-only inputs** (Rule 4 in `SKILL.md`): read them, never copy them into a public file, a suggestion, a commit or GitHub.

## 1. The student's material

| Folder / file | What goes in it |
|---|---|
| `mes-copies/` | The student's graded copies: the copie, the teacher's margin comments, the *appréciation générale*, the grade, and the *rapport de correction* if there is one. One file or scan per copie; the file name should say matière, exercice, date. |
| `mes-annales/` | Annales corrigées: sujet + corrigé (from this professor or this course first, then from the faculty, then found online). |
| `mes-attentes-prof.md` | The grid the skill builds from the two folders above (section 2). The student can edit it. |

If a folder doesn't exist or is empty, say so in one line and use `methode-fac.md` and annales found online (`correction-copies.md` §1b).

## 2. Building `mes-attentes-prof.md`

Build it the first time the student asks for a correction and the folders contain something, and update it each time a new graded copie or annale is added. Ask before writing the file.

### From real teacher appreciations (`mes-copies/`)

For each comment and appréciation, quote it **as written** (abbreviations included), then classify it:

- **Valorisé** (the teacher rewarded it: "bonne problématique", "plan pertinent", ✓ in the margin, a high grade on that part)
- **Sanctionné** (it cost points: "HS", "paraphrase", "réf ?", "pb mal posé", a crossed-out passage)
- **Exigence de forme** (presentation, length, citations, intro structure)

Group the same expectation across copies and count how often it comes up. A comment seen on 3 copies matters more than one seen once.

### From annales corrigées (`mes-annales/`)

Read each corrigé and note the **good practices you can actually see in it**, each with the annale it comes from:

- how the **problématique** is phrased (question, tension between two rules, "dans quelle mesure…")
- the **plan**: type (I/II, A/B), how titles are worded (verbs, nominal, apparent or not), balance between parts
- the **accroche** and the steps of the introduction (définitions, intérêt, contexte, annonce de plan)
- how many **arrêts and articles** are cited, and how (name, date, court, rule in one line)
- how the corrigé **uses the sujet's words**, its transitions (chapeaux), its conclusion (or absence of one)
- length and density, if visible

Only describe what is in the corrigé. Don't invent a rule from one example: say "dans le corrigé 2024 de M. X" rather than "le prof exige".

### Format of `mes-attentes-prof.md`

```markdown
# Attentes de mes correcteurs
Mis à jour le JJ/MM/AAAA · Sources : N copies notées, M annales corrigées

## Ce qui est valorisé
| Attente | Vue dans | Remarque d'origine (citée) |
|---|---|---|
| Problématique formulée comme une tension entre deux règles | 3 copies, corrigé 2024 | « bonne pb, bien posée » (copie du 12/10) |

## Ce qui est sanctionné
| Erreur | Vue dans | Remarque d'origine (citée) | Comment l'éviter |
|---|---|---|---|

## Bonnes pratiques des annales
| Pratique | Annale | Ce qu'on voit dans le corrigé |
|---|---|---|

## Différences avec la méthode de la fac
- [where the teacher's real expectations differ from methode-fac.md]
```

## 3. Using it in Mode 5

1. Before the generic checklists, check the copie against `mes-attentes-prof.md`: each **sanctionné** item the copie repeats is an error to point out, citing the original comment ("Ton prof a déjà noté « paraphrase » le 12/10 : ici aussi…"). Each **valorisé** item and each **bonne pratique** the copie follows is a strength to name.
2. Rank errors by real cost: an error the teacher has already sanctioned comes before an error only the generic method mentions.
3. For an indicative grade, calibrate on the grades in `mes-notes.md` and the appréciations in `mes-copies/`, and say so.
4. When the teacher's real expectations and `methode-fac.md` disagree, follow the teacher for that course and mention the difference.
5. After a `/lex-retour`, offer to add the new comments to `mes-attentes-prof.md`.

Don't quote long passages of a corrigé or a copie in the output: short quotes, with where they come from.
