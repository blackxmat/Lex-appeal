# Mode 2 : Vérifier (fact-check)

**20 or more checkable claims and a subagent tool (Agent / Task)?** Read `verificateurs.md` and follow it (lots by source type, parallel vérificateurs, blind contre-vérification of ⚠️ and ❌). This applies wherever Mode 2 runs: alone, in Mode 1 step 3, and for the *fond* in Mode 5. Otherwise check the claims yourself, as below. The student sees the same report either way.

Quote each claim exactly as written: the report points at problems, it doesn't rewrite the notes. If the student also wants corrected notes, do Mode 1 with ⚠️ blocks.

## 1. Extract the claims

References (articles, lois, décisions) are where hallucinations hide: follow `controle-references.md` (the script that lists them, lookup calls, other spellings, reassigned numbers, four points to compare).

Go through the document and list every statement that can be checked:

- article numbers and what they say
- case references (court, date, solution)
- dates of laws, reforms, constitutional revisions
- definitions presented as legal definitions
- figures (taux, seuils, montants, délais, majorités)
- calculations (délais, montants, impôt)
- "X is competent for Y", "the rule is Z" statements about institutions

Skip opinions, plans and transitions. Quote each claim **exactly** as written.

## 2. Check each claim

For each one, find the official source (SKILL.md "Official sources, in short"; `sources-officielles.md` only if you need more) and open it. Compare the text, not your memory. For calculations, redo them and show your working.

With fewer than 20 claims and no subagent, take each ⚠️ and ❌ a second time before writing the report (`controle-references.md` §6).

## 3. Verdict scale

| Verdict | Meaning |
|---|---|
| ✅ **Confirmé** | The official source says the same thing, and it is in force today |
| ⚠️ **À nuancer** | The rule is right today, but the reference is wrong or renumbered, or the claim is incomplete, partially modified or omits a condition (« présomption d'innocence, art. 9 C. civ. » instead of 9-1: right rule, wrong article) |
| ❌ **Inexact** | The rule itself is wrong today: the official source says something different, the text was repealed with no equivalent, or the rule was true only before a reform (say « ancien droit ») |
| ❓ **Non vérifiable** | No official source found (old case without online text, figure without a source, access problem) |

A wording difference that doesn't change the rule is ✅, with the exact wording in the comment. ⚠️ is for something that would cost the student points.

A claim about the **state of the law at a past date** (for example a course on legal history) is ✅ if it was true then; say so in the comment.

## 4. Report format

```markdown
## Vérification : [titre]
Date : JJ/MM/AAAA · Routes utilisées : … · bloquées : …

### Résumé
- X affirmations vérifiées : ✅ a · ⚠️ b · ❌ c · ❓ d
- Points importants : [the 1 to 3 things the student must fix or ask about]

### Détail
| # | Affirmation (citée telle quelle) | Verdict | Source officielle | Commentaire |
|---|---|---|---|---|
```

Keep comments short and factual (≤ 25 words each). No text after the table except the routes line and, if useful, one line on what to ask the professor. Keep the technical terms used in the notes; if the official text uses a different term, quote both and explain the difference rather than choosing one.

## 5. Honesty rules

- Never mark ✅ from memory alone. If you couldn't open a source, the verdict is ❓ with "vérifié de mémoire, à confirmer" in the comment.
- If a source contradicts the professor, present it neutrally: the professor may be teaching an older state of the law on purpose, or simplifying. Recommend asking them.
- Say which sources you could not access (site down, paywall, no internet tool).
