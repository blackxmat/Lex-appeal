# Mode Vérifier : method

## 1. Extract the claims

Go through the document and list every statement that can be checked:

- article numbers and what they say
- case references (court, date, solution)
- dates of laws, reforms, constitutional revisions
- definitions presented as legal definitions
- figures (taux, seuils, montants, délais, majorités)
- formulas and calculations (finance, comptabilité)
- "X is competent for Y", "the rule is Z" statements about institutions

Skip opinions, plans and transitions. Quote each claim **exactly** as written.

## 2. Check each claim

For each one, find the official source (see `sources-officielles.md`) and open it. Compare the text, not your memory. For calculations, redo them and show your working.

## 3. Verdict scale

| Verdict | Meaning |
|---|---|
| ✅ **Confirmé** | The official source says the same thing, and it is in force today |
| ⚠️ **À nuancer** | Basically right but: renumbered, partially modified, incomplete, true only before a reform, or depends on conditions the notes omit |
| ❌ **Inexact** | The official source says something different, or the text was repealed with no equivalent |
| ❓ **Non vérifiable** | No official source found (old case without online text, figure without a source, access problem) |

A claim about the **state of the law at a past date** (for example a course on legal history) is ✅ if it was true then; say so in the comment.

## 4. Report format

```markdown
## Vérification : [titre]
Date : JJ/MM/AAAA · Sources consultées : Légifrance, …

### Résumé
- X affirmations vérifiées : ✅ a · ⚠️ b · ❌ c · ❓ d
- Points importants : [the 1 to 3 things the student must fix or ask about]

### Détail
| # | Affirmation (citée telle quelle) | Verdict | Source officielle | Commentaire |
|---|---|---|---|---|
```

Keep comments short and factual. Keep the technical terms used in the notes; if the official text uses a different term, quote both and explain the difference rather than choosing one.

## 5. Honesty rules

- Never mark ✅ from memory alone. If you couldn't open a source, the verdict is ❓ with "vérifié de mémoire, à confirmer" in the comment.
- If a source contradicts the professor, present it neutrally: the professor may be teaching an older state of the law on purpose, or simplifying. Recommend asking them.
- Say which sources you could not access (site down, paywall, no internet tool).
