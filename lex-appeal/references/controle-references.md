# Contrôle des références (anti-hallucination)

Read this whenever a mode has to check, quote or add an article, a loi, a décret, an ordonnance or a court decision. A reference is confirmed only when **number, date, subject and status** all match the official text. A number that exists proves nothing by itself.

## 1. List the references

With code execution: `python3 scripts/reperer_references.py fichier.md` (extract PDF or Word to text first). One line per reference: line, type, reference, warnings (`‼` impossible date or number, `⚠` reassigned Code civil number, spellings to try). It reads patterns, not meaning: skim the text for what it missed (« l'arrêt Blanco », « la loi Badinter »). Without code execution, list them by hand.

A `‼` is something to check, not a verdict: it may be a typo in the notes.

## 2. Find the official text

| Reference | OpenLegi call |
|---|---|
| Article of a code | `rechercher_code(search="1240", code_name="Code civil", champ="NUM_ARTICLE", page_size=2)`; the code name must be exact |
| Several articles of the **same** code | `rechercher_code(search="1103 1104 1193", code_name="Code civil", champ="NUM_ARTICLE", type_recherche="UN_DES_MOTS", page_size=10)`: all the articles needed from that code in one request, 10 numbers at most (split larger sets). OpenLegi takes one code per request |
| Article of a loi | `rechercher_dans_texte_legal(search="7", text_id="78-17", champ="NUM_ARTICLE")` |
| Loi, ordonnance, décret | `recherche_journal_officiel(search="2016-131", champ="NUM")` |
| Cour de cassation, cour d'appel | `rechercher_jurisprudence_judiciaire(search="17-19.963", champ="NUM_AFFAIRE", panorama=True)` |
| Several decisions of the Cour de cassation or cours d'appel | `rechercher_jurisprudence_judiciaire(search="97-17.378 93-18.632", champ="NUM_AFFAIRE", type_recherche="UN_DES_MOTS", panorama=True, page_size=10)`: all the numbers in one request, 10 at most (split larger sets) |
| Conseil d'État, cours administratives | `rechercher_jurisprudence_administrative(search="108243", panorama=True)` |
| Conseil constitutionnel | `rechercher_decisions_constitutionnelles(search="71-44", champ="NUM_DEC", panorama=True)` |

**Grouped search**: put in the new number too when the script warns that one was renumbered (« 1116 » → add 1137). Tick off each number you asked for against the numbers in the answer. Use only the articles whose exact number came back (`1103` is not `1103-1`). If the answer says there are more results than shown, ask for the next page. For the missing ones, send one last grouped request with the other spellings (below) or the right code, before saying « introuvable ». Never fill a gap from memory.

For decisions, start with `panorama=True` and a small `page_size`; open the full decision (`get_decision_*`) only when the solution itself has to be compared. Without OpenLegi: official sites (SKILL.md, "Official sources, in short").

No number (old or famous decision): search by court, date (`date_debut` = `date_fin`) and two or three words of the subject.

### Try the other spellings before saying « introuvable »

Légifrance matches the number as it writes it: `R. 442-1` returns nothing, and in the Code de l'urbanisme `R442-1` returns nothing either while `R*442-1` exists. Send all the spellings in one grouped request: `search="R442-1 R*442-1 R**442-1"`, `type_recherche="UN_DES_MOTS"` (same with `D`; `L` has no star). Then check the **code**: the same number can exist in another one.

## 3. Compare the four points

| Point | Compare | Typical trap |
|---|---|---|
| **Number** | article, loi, pourvoi, decision | one pourvoi can give two decisions (renvoi, then arrêt): pick the one with the right date |
| **Date** | decision date, or signature date of a text | the JORF publication date differs from the signature date |
| **Subject** | what the text actually says vs. what the notes make it say | real number, unrelated content |
| **Status** | `VIGUEUR`, modified, repealed, transferred; `Date début vigueur` | the current version did not exist at the date the notes talk about |

`VIGUEUR` only says the article with that number is in force **today**, not that it is the rule the notes mean.

## 4. Reassigned numbers

The 2016 reform (ordonnance n° 2016-131, in force 1 October 2016) moved the contract, tort and proof articles of the Code civil, and **reused the old numbers**. Searching « 1382 » returns a current article about presumptions, while the fault rule is now article 1240. The same happens in other recodified codes (consommation, travail, commerce).

So when the subject doesn't match the number:

1. Decide which text the sentence means (date of the course, of the facts, of the decision quoted).
2. For an old Code civil number, take the new one from the script's warning and **open it** to confirm: the table is a hint, not a source. A rule can be split, rewritten or dropped (the old « cause » has no article).
3. Verdict ⚠️ « renuméroté » with both numbers. Quoting « ancien article 1382 » for facts or decisions before the reform is correct.

## 5. Verdicts

Use the scale of `verification.md` §3 (✅ ⚠️ ❌ ❓).

**No result is not proof of invention.** The database is partial (old or unpublished decisions, cours d'appel) and searches are literal. ❌ needs an official text that says the rule or the date is wrong. If only the article number is wrong and the rule is right, the verdict is ⚠️, with the right article. Nothing found after the other spellings and one search by subject: ❓ « introuvable », with what was tried and a Légifrance search link. Say a reference looks invented only when an official source contradicts it.

## 6. Second look (fewer than 20 claims, no subagent)

A false alarm costs the student, who is graded on the professor's version. Before writing the report, take each ⚠️ and ❌ again from the claim alone: search by **subject** (not the same number query), read the official text, decide, then compare with the first verdict. Same result: keep it. Different: open both sources and keep what the text shows; ❓ « avis divergents » only if neither settles it. Reuse what is already open; don't re-check the ✅.

With 20 or more claims and subagents, `verificateurs.md` does this instead.
