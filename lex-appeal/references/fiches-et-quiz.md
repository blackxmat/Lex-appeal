# Modes 3 et 4 : Fiches de révision et quiz

Read only the section for your mode. Build from the professor's notes first: their plan (I, A, 1…) and vocabulary are what the exam expects. If `methode-fac.md` exists, read only its fiche d'arrêt section for arrêts in a fiche, and the section for the exercise when a quiz has method questions. Write long output to a file when the student works with files, and give the path.

## Fiche de révision : template

```markdown
# [Matière] · [Chapitre / thème]
*Fiche établie à partir du cours de [professeur, si connu] · Ajouts ➕ vérifiés sur sources officielles au JJ/MM/AAAA*

## Plan du cours
I. …
  A. …
  B. …
II. …

## Définitions à connaître
- **[terme technique]** : « [définition du cours, mot pour mot] »
  ➕ *Définition légale / officielle* : « … » (source)

## Textes
| Article | Ce qu'il dit (citation courte) | Statut |
|---|---|---|
| Art. 1240 C. civ. (ex-1382) | « Tout fait quelconque de l'homme, qui cause à autrui un dommage, oblige celui par la faute duquel il est arrivé à le réparer. » | En vigueur |

## Jurisprudence
| Arrêt | Juridiction, date | Apport (1 phrase) |
|---|---|---|

## Distinctions à ne pas confondre
| Notion A | Notion B | Différence |
|---|---|---|
| **nullité** | **résolution** | La nullité sanctionne un vice à la formation ; la résolution, une inexécution après la formation |

## Pièges classiques
- …

## Glossaire
- **[terme]** : explication (terme conservé tel quel)
```

Guidelines:
- Include: plan, key definitions, articles (number + short official quote), arrêts (name, date, court, rule in one line), distinctions, pitfalls, mini glossary.
- The professor's plan and definitions come first and word for word. Additions are marked ➕.
- One idea per line. Bold the technical terms. No paraphrasing of definitions the professor dictated.
- 1 to 2 pages per fiche. Split long chapters.
- For finance: add a "Formules" section (formula, what each letter means, a worked example with numbers) and, for accounting, the PCG account numbers (e.g. 512 Banque, 401 Fournisseurs, 411 Clients).

## Quiz : formats

Base questions on the student's course, then on verified official sources. Mix at least three formats per quiz. Default: 10 questions. Corrigé answers: the answer, a justification of 1 to 3 lines, the source; no essays.

1. **QCM** – 4 options. Say "une seule bonne réponse" or "plusieurs bonnes réponses possibles". Wrong options must be plausible (an old article number, a neighbouring notion, the wrong court).
2. **Vrai / Faux + justification** – the student must justify; the corrigé gives the article or arrêt.
3. **Définition à compléter** – "La ______ est la sanction d'un contrat qui ne respecte pas les conditions de sa formation." → **nullité**.
4. **Quel article ? / Quel arrêt ?** – from a quote or a rule to the reference, or the reverse.
5. **Cas pratique (droit)** – 5 to 10 lines of facts. Corrigé follows the method: faits qualifiés → problème de droit → règle (articles, arrêts) → application aux faits → solution.
6. **Exercice chiffré (finance / compta / éco)** – a calculation (intérêts simples/composés, VAN, TRI simple, seuil de rentabilité, écritures au journal, ratios). Corrigé with formula, steps and result, units included.

### Layout

```markdown
# Quiz · [thème] · [niveau : facile / moyen / partiel]

## Questions
1. …
2. …

---

## Corrigé
1. **Réponse : B.** Explication… Source : …
```

In an interactive chat, offer: "Tu veux que je te pose les questions une par une ?" Then ask one, wait, correct with the source, keep a score, and at the end list the notions to review.

### Rules
- Technical terms in the question and the answer are the exact ones from the course.
- Every answer that relies on a rule cites its source (article, arrêt, or "cours du professeur").
- Put ❓ only on a claim you actually tried and failed to verify, once, at the end of its sentence. Never on a plain label or a distractor you are merely naming (e.g. « 706 Prestations de services »).
- Don't test outside the course unless the student asks for "aller plus loin"; label such questions ➕.
- Vary difficulty: some recall, some application, one or two "partiel" style.
