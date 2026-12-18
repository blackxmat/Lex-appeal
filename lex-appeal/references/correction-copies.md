# Mode Corriger ma copie : checklists and feedback format

## Table of contents
1. Material to ask for
2. Standard method checklists (dissertation, commentaire d'arrêt, fiche d'arrêt, cas pratique, finance)
3. Legal vocabulary errors
4. Form
5. Feedback format
6. Recurring mistakes file

**The student's faculty method in `methode-fac.md` takes priority over everything in this file.** Use this file for the feedback format, the online search for annales, and as a fallback where the faculty method says nothing.

The checklists below are the usual French university method (the one taught in L1 and set out in method guides such as Dalloz's *Méthodes du droit*). When the student provides their professor's corrigé, barème or method document, **those take priority** over these defaults: professors differ (some want a *plan en deux parties* strictly, some accept three; some want the *fiche d'arrêt* written out in a commentaire, some don't).

---

## 1. Material to ask for

Ask once, in a short list, only for what's missing:

1. Le sujet exact et le type d'exercice
2. Des **annales corrigées** / un corrigé type de ce professeur ou de cette matière
3. Le **barème** ou les remarques du professeur sur une copie précédente
4. Le **document de méthode** à suivre (Dalloz, guide de la fac, consignes du chargé de TD)
5. Entraînement ou copie à rendre pour une note ?

How to use annales corrigées: identify what the corrigé expected (problématique, plan, the key arrêts and articles, the *apport* of the decision), then compare point by point. Say clearly "le corrigé attendait X, ta copie fait Y".

## 1b. Finding annales corrigées online

When the student has no corrigé, look for one on the same exercise or theme before correcting, and say what you found:

- Dalloz Étudiant (free method sheets, sujets and corrigés): `site:dalloz-etudiant.fr commentaire d'arrêt corrigé <thème>`, `site:dalloz-etudiant.fr dissertation corrigée <thème>`, `site:dalloz-etudiant.fr fiche méthode <exercice>`
- Faculty and tutorat sites: `"annales" "corrigé" "L1" droit <matière> <thème>`, `"sujet d'examen" "corrigé" "introduction au droit"`
- For an arrêt: search its number or name with "commentaire" and "corrigé".

Rules: only use a page you actually opened (Dalloz content behind a paywall is out of reach; never claim to have read it); quote briefly, summarise, and give the link; compare the student's copie with what the corrigé expected (problématique, plan, key arrêts and articles, portée); when the corrigé's method differs from the faculty method, follow the faculty method and tell the student.

## 2. Method checklists

### Dissertation juridique
- **Introduction**: accroche (pertinente, juridique, pas une généralité vague) · définition des termes du sujet · délimitation (dans le temps, l'espace, la matière) · intérêt du sujet (théorique et pratique) · **problématique** (one real question, not a restatement of the sujet) · **annonce de plan** (I et II)
- **Plan**: usually two parts and two sub-parts (I A/B, II A/B), titles that answer the problématique and carry an idea, not just a theme ("Une protection renforcée…" rather than "La protection"); balanced parts
- **Chapeaux** after I and II announcing A and B; **transitions** between parts
- Each sub-part: argument + legal support (article, arrêt, doctrine if allowed) + analysis, not a list of facts
- No conclusion is often expected in French law dissertations; if there is one, it's short and opens up. Follow the professor.
- Common errors: hors sujet, plan descriptif (historique ou "notion / régime" without a thesis), problématique absente, récitation du cours sans lien avec le sujet, parties déséquilibrées

### Commentaire d'arrêt
- **Introduction / fiche d'arrêt**: accroche · **faits** (qualified legally, chronological, no unnecessary detail) · **procédure** (instances, who appealed, *pourvoi*) · **prétentions** des parties / moyens · **problème de droit** (abstract, legal question) · **solution** (the court's answer, with the *attendu* or *motif* that matters) · annonce de plan
- **Plan**: explains the **sens** (what the court decided and on what basis), the **valeur** (is it a good solution? consistent with texts and earlier case law?) and the **portée** (arrêt de principe ou d'espèce, published at the Bulletin, later reforms or reversals)
- The plan must comment on *this* decision, not recite the course on the theme
- Common errors: paraphrase of the decision, dissertation disguised as commentaire, confusing faits and procédure, problème de droit stated in factual terms, forgetting the portée (especially when the 2016 reform or a later revirement changed the rule)

### Fiche d'arrêt (alone)
Faits · procédure · prétentions · problème de droit · solution, each short and precise. Check the **qualification juridique** of facts and parties (demandeur au pourvoi, défendeur, cour d'appel, cassation / rejet).

### Cas pratique
- For each issue: **faits** utiles qualifiés → **problème de droit** → **règle** (article, arrêt) → **application** aux faits (the part students skip) → **solution / conclusion** for this issue
- One syllogism per legal question; spot all the questions in the facts; consider alternatives ("à titre subsidiaire")
- Common errors: answering without the rule, rule without application, missing a question hidden in the facts, citing an outdated article number

### Finance, comptabilité, économie
- Formula stated before the numbers · units and periods (annual vs monthly rate) · correct PCG account numbers and balanced journal entries · rounding said and consistent · interpretation of the result in one sentence (a VAN > 0 means…)
- Check every calculation by redoing it; show the correct working

## 3. Legal vocabulary errors

A wrong technical term is an error of substance, not of style. Explain it, never replace it silently:

> Tu écris « le contrat est **résilié** » pour un contrat de vente inexécuté : le terme attendu est **résolution** (anéantissement rétroactif pour inexécution, art. 1224 et s. C. civ.). La **résiliation** ne vaut que pour l'avenir et concerne surtout les contrats à exécution successive.

Frequent confusions in L1: nullité / résolution / résiliation / caducité · cassation / annulation / infirmation · pourvoi / appel · demandeur / défendeur / appelant / intimé · arrêt / jugement / ordonnance / décision · loi / règlement / ordonnance · capacité / pouvoir · actif / patrimoine · capitaux propres / dettes.

## 4. Form

Spelling, grammar, syntax, sentence length, register (no "je", no familiar words), consistent tenses, references written properly (art. 1240 C. civ. ; Cass. civ. 1re, date, n°), titles visible, handwriting/presentation if the student mentions it. Group small form errors together instead of commenting each one.

## 5. Feedback format

```markdown
# Correction : [type d'exercice] · [sujet]
Références utilisées : [annales corrigées de …, méthode Dalloz fournie, barème…] ou « méthode universitaire standard (pas de corrigé fourni) »

## Ce qui fonctionne
- …

## Erreurs, de la plus coûteuse à la moins coûteuse
| # | Passage (cité tel quel) | Type | Problème | Pourquoi ça coûte des points | Conseil | Source |
|---|---|---|---|---|---|---|
| 1 | « … » | Méthode | Pas de problématique | Le correcteur ne voit pas la question à laquelle tu réponds | Formule une vraie question juridique après l'intérêt du sujet | Méthode fournie, p. … |

Types : Fond · Méthode · Vocabulaire · Forme

## Exemple de correction (une phrase)
Ta phrase : « … »
Exemple de reformulation : « … »

## 3 priorités pour la prochaine copie
1. …

## Estimation indicative (si demandée)
Entre X et Y/20, parce que… Seule la note du professeur fait foi.
```

## 6. Recurring mistakes file

If the student agrees, create or update `mes-erreurs-recurrentes.md`:

```markdown
| Erreur | Type | Fois | Dernière fois | Comment l'éviter |
|---|---|---|---|---|
| Problématique qui répète le sujet | Méthode | 3 | Dissertation 12/12 | Poser une question qui oblige à prendre parti |
```

Next correction: read this file first, check the new copie against each line, and tell the student which mistakes are gone and which remain.
