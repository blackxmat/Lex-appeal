# Mode 5b : Copie déjà corrigée par le professeur (comments and grade)

Use this when the student brings back a copie the teacher has already graded. The teacher's comments and grade are the reference: you **explain** them, you don't re-grade. Read `methode-fac.md` §1 and the section for this exercise only (if it exists), and `mes-erreurs-recurrentes.md` / `mes-notes.md` if they exist.

## Steps

1. **The teacher's correction comes first.** Never contradict the grade or a comment. If a comment seems wrong (e.g. a legal point that changed), say it neutrally as a question the student could ask the teacher.
2. **Decode every comment**: quote it as written (HS, paraphrase, pb ?, réf ?, imprécis…), say what it means, which method rule it points to, and how to fix it, with one short example when useful. Illegible or ambiguous: say so rather than guess.
3. **Explain the grade**: where points were most likely lost and gained (fond, méthode, vocabulaire, forme), consistent with the grade. Use the barème or class report if given; otherwise call it an estimate.
4. **What would have earned more**: the 3 changes that mattered most, ranked, each tied to a teacher comment.
5. **What the teacher didn't mark**, only after that, separated and brief (« Points que ton professeur n'a pas relevés, mais à surveiller »).
6. **Keep track** (offer it by naming the files, « je peux noter ta note dans `mes-notes.md` et les remarques dans `mes-erreurs-recurrentes.md` », then do it if the student agrees): add the remarks to `mes-erreurs-recurrentes.md` marked « relevé par le prof »; add a line to `mes-notes.md`; add the remarks to `mes-attentes-prof.md` (valorisé / sanctionné, see `attentes-prof.md`).
7. If the student thinks the grade is unfair, help them understand it first; if they still want to talk to the teacher, help them prepare 2 or 3 precise, polite questions about the method, not a complaint.

## What to collect
The copie (text, file or photos), the comments (margin notes, *appréciation générale*, written report, class *rapport de correction*), the grade and, if any, the barème and the sujet. Photos of handwriting: transcribe what you can read and mark « [illisible] » rather than guessing.

## Common margin comments and what they usually mean

| Comment | Usually means | Rule to check (`methode-fac.md`) |
|---|---|---|
| HS / hors sujet | The passage doesn't answer this sujet or this document | Dissertation: cerner le sujet · Commentaire: test de la dissertation déguisée |
| Paraphrase | Repeats the text without adding knowledge or portée | Commentaire: paragraphe en trois temps |
| Récitation / « cours » | Course content not linked to the sujet or the document | Démontrer, pas réciter |
| Pb ? / problématique ? | Missing, or just the sujet turned into a question | Problématique fermée et juridique |
| Plan descriptif / catalogue | Titles are themes, parts don't demonstrate anything | Titres-idées, couple conceptuel |
| Plan linéaire | Follows the order of the text | Regrouper les idées par enjeu |
| Titre ? / verbe | Title missing, too long, or with a conjugated verb | Titres sans verbe conjugué |
| Chapeau ? / transition ? | Missing announcement of A and B, or missing link | Plan: chapeau et transitions |
| Réf ? / source ? / art. ? | A rule given without its article or arrêt | Argument → explication → illustration |
| Imprécis / vague | Wrong or approximate legal term, or a statement too general | Vocabulaire juridique précis |
| Confusion | Two notions mixed up (résolution / résiliation, cassation / appel…) | résolution ≠ résiliation, cassation ≠ appel, nullité ≠ résolution |
| Juridiquement faux | Legal error | Check with Mode 2 and give the correct rule with its source |
| Jugement de valeur | Opinion or moral judgement instead of legal argument | Strictement juridique |
| Anachronisme | Text read with today's institutions | Commentaire: pièges |
| Faits / procédure ? | Fiche d'arrêt elements missing or not qualified | Fiche d'arrêt template |
| Déséquilibré | One part much shorter than the other | Intro ≈ I ≈ II |
| Expression / style / orth. | French, register, spelling | Consignes générales |
| ✓ / Bien / Oui | This passage earned points: keep doing it | Point it out as a strength |

Meanings vary between teachers: if the context doesn't make a comment clear, give the most likely reading and say it should be confirmed with the teacher.

## Output format

```markdown
# Retour de copie : [exercice] · [sujet] · Note : X/20

## Ce que ton professeur a apprécié
- « [comment] » (p. 2) : …

## Ses remarques, une par une
| # | Remarque du prof (telle quelle) | Où | Ce que ça veut dire | Règle (méthode de ta fac) | Comment corriger |
|---|---|---|---|---|---|

## Pourquoi cette note
Estimation de la répartition (le barème du prof, s'il existe, fait foi) :
| Critère | Ce qui a coûté des points | Ce qui en a rapporté |
|---|---|---|
| Fond | … | … |
| Méthode | … | … |
| Vocabulaire | … | … |
| Forme | … | … |

## Les 3 changements qui t'auraient rapporté le plus
1. … (lié à la remarque n° …)

## Points que ton professeur n'a pas relevés (à surveiller)
- … (court)

## Suivi
- Ajouté à `mes-erreurs-recurrentes.md` : …
- Ajouté à `mes-notes.md` : [date] · [matière] · [exercice] · X/20
```

## Grade history (`mes-notes.md`)

```markdown
| Date | Matière | Exercice | Sujet | Note | Prof | Remarques principales |
|---|---|---|---|---|---|---|
| 12/11 | Droit constitutionnel | Commentaire | Discours de Bayeux | 9/20 | Mme X | paraphrase, plan linéaire, bonne intro |
```

Use it to (1) show progress over time (« +3 points en méthode depuis novembre »), (2) spot what each teacher penalises most, and (3) calibrate your indicative grades on unmarked copies for the same teacher and exercise. Never present a calibrated estimate as the grade the teacher will give.

## Recurring mistakes (`mes-erreurs-recurrentes.md`)

```markdown
| Erreur | Type | Fois | Dernière fois | Comment l'éviter |
|---|---|---|---|---|
| Paraphrase du texte | Méthode | 2 | Commentaire 12/11 (relevé par le prof) | Paragraphe en trois temps : idée, explication, portée |
```
