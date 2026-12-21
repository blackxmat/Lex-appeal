# Mode 6: Notions clés (terms, principles, concepts to revise)

Goal: a list the student can learn for the exam, where every entry uses the **original vocabulary** of the course and of the official texts, with the **exact definitions**.

## 1. What to extract

Go through the course in order and pick out:

- **Termes techniques**: every term the course defines or uses as a term of art (nullité relative, résolution, capitaux propres, acte administratif unilatéral…).
- **Grands principes**: principles and adages (force obligatoire du contrat, *pacta sunt servanda*, principe de légalité, non-rétroactivité, *nemo auditur*…), with their legal basis.
- **Grands concepts**: the structuring notions of the chapter (hiérarchie des normes, responsabilité du fait d'autrui, bilan / compte de résultat…).

Prioritise: what the professor defined, then what appears in headings, then what comes up several times. Skip everyday words.

## 2. For each entry

| Field | Content | Rule |
|---|---|---|
| **Terme** | The term exactly as written in the course | Never a synonym (Rule 2) |
| **Définition du cours** | The professor's definition, word for word, in quotes | If the course gives none, write « pas de définition dans le cours » |
| **Définition officielle** | The definition from an official source: the code article that defines it, Légifrance, vie-publique.fr, service-public.fr, the PCG (ANC) for accounting, BOFiP for tax | With its link and version date (Rule 3). If none was found: ❓ non vérifié |
| **Fondement** | The article(s) or leading arrêt(s) | Official source only |
| **Précisions** | Conditions, exceptions, regime, in a few lines | Keep the course's words |
| **À ne pas confondre avec** | Neighbouring terms and the difference (résolution ≠ résiliation) | |
| **Ancien / nouveau** | Former name or number if a reform changed it (cause → contenu, art. 1134 → 1103) | |

When the course definition and the official one differ, show both and explain the difference; never pick one silently. Verify the official definitions as in Mode 2 (with subagents only if there are 20 or more, `verificateurs.md`).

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
- **flashcards** (recto: terme ; verso: définition du cours + source), as a table or in a format they can import (CSV recto;verso for Anki);
- a **quiz** on the notions (Mode 4).
