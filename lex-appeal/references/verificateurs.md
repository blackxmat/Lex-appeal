# Vérification par sous-agents (vérificateurs en parallèle)

Use this when Mode 2 runs (alone, inside Mode 1 step 3, or inside Mode 5 for the *fond*) **and** both conditions hold:

- you have a tool that starts subagents (Agent / Task tool), and
- the document has **20 or more** checkable claims.

Below that, working alone was faster, cheaper and at least as accurate in tests (December 2026).

Otherwise, check the claims yourself one by one, as described in `verification.md`. The result must look the same to the student either way: one table, one verdict per claim.

## Roles

| Role | Who | Job |
|---|---|---|
| **Chef d'orchestre** | You (the main session) | Extract the claims, make all the OpenLegi requests, split the claims into lots, launch the vérificateurs, launch the contre-vérificateur, check the links, write the report |
| **Vérificateur** | 1 subagent per lot, max 4, in parallel | Check its claims against official sources and return one row per claim |
| **Contre-vérificateur** | 1 subagent, after the vérificateurs | Re-check only the ⚠️ and ❌ claims, without seeing the first verdict |

## Step 1: Extract and number the claims

Follow `verification.md` §1. Read the document in parts if it is long (SKILL.md, "Saving tokens"). Give each claim a number (C1, C2…) and quote it **exactly** as written, with the heading or paragraph it comes from (the context changes the meaning: "art. 6" in a chapter on the Constitution is not "art. 6" in a chapter on the Code civil).

## Step 2: Make the lots

Group claims by the kind of source that will answer them, so each vérificateur searches one family of sites:

1. **Codes et lois** (Code civil, Code de commerce, Constitution, lois, ordonnances)
2. **Jurisprudence judiciaire** (Cour de cassation, cours d'appel)
3. **Jurisprudence administrative et constitutionnelle** (Conseil d'État, Conseil constitutionnel, CJUE, CEDH)
4. **Droit fiscal et finances publiques** (BOFiP, impôts.gouv, budget.gouv, Cour des comptes ; droit bancaire et financier : AMF, ACPR)

Rules:
- At most **4 lots**, and at most about **10 claims per lot**. If a lot is bigger, split it; if there are more than 40 claims, run the lots in several waves.
- Merge small lots (fewer than 3 claims) with the closest one.
- If OpenLegi is connected, **you** make all its requests before launching anyone, one grouped request per code with everything all the lots need, then one for the decisions of the Cour de cassation and cours d'appel (10 numbers at most per request, split larger sets), then the rest, one request at a time (SKILL.md, "Plan before you query"). The shared access allows 30 requests per 5 minutes for everyone together, so subagents never call OpenLegi. Put each result (extract, status, date, link) in the prompt of the lot that needs it.

## Step 3: Launch the vérificateurs (in parallel)

Start all lots in the same turn. Each subagent starts with no memory of the conversation, so its prompt must contain everything. Use this template:

```text
Tu es un vérificateur de faits juridiques pour un étudiant en licence de droit (France).

Affirmations à vérifier (citées telles quelles, ne les reformule pas) :
C3 — [section : …] « … »
C7 — [section : …] « … »
…

Textes officiels déjà obtenus par OpenLegi (extrait, état, date, lien) :
C3 — …

Méthode :
- Si le texte officiel est fourni ci-dessus, compare avec lui : il compte comme source ouverte. Sinon, trouve la source OFFICIELLE et ouvre-la. Compare le texte, pas ta mémoire.
- N'appelle jamais OpenLegi. Ordre des routes : (1) textes fournis ci-dessus ; (2) recherche web limitée aux sites officiels [liste du lot, tirée de sources-officielles.md] ; (3) sinon verdict ❓, avec la référence à chercher en commentaire.
- Compare le numéro, la date, l'objet et l'état ; un numéro peut avoir été réattribué (Code civil, 2016 : 1382 → 1240).
- Légifrance refuse souvent les chargements automatiques (403) : ne réessaie pas, passe à la route suivante.
- Vérifie le statut du texte : en vigueur, modifié, abrogé, transféré (renuméroté).
- Pour un calcul, refais-le et montre le détail.

Interdits :
- Ne jamais inventer un lien, un identifiant (LEGIARTI, JURITEXT), une date ou un numéro de décision. N'indique un lien que s'il vient d'un résultat d'outil que tu as obtenu.
- Ne jamais remplacer un terme technique par un synonyme. Si le texte officiel emploie un autre terme, cite les deux.
- Jamais ✅ de mémoire : sans source ouverte, le verdict est ❓.
- Un blog, Wikipédia ou un forum peut aider à trouver la référence, jamais la prouver. N'accède jamais à Dalloz.

Verdicts : ✅ Confirmé (source officielle identique, en vigueur) · ⚠️ À nuancer (règle juste aujourd'hui, mais article faux ou renuméroté, modifié en partie, incomplet) ; une différence de rédaction qui ne change pas la règle reste ✅, avec la formule exacte en commentaire · ❌ Inexact (règle fausse aujourd'hui, abrogée sans équivalent, ou vraie seulement avant une réforme) · ❓ Non vérifiable (pas de source officielle ouverte). Une affirmation sur l'état du droit à une date passée est ✅ si elle était vraie alors.

Réponds UNIQUEMENT avec ce tableau, une ligne par affirmation, dans l'ordre :
| # | Verdict | Extrait du texte officiel (≤ 40 mots) | Lien | Version / date de consultation | Route utilisée | Commentaire (≤ 30 mots) |
Puis une ligne : « Routes bloquées : … ».
```

Fill in the site list for the lot (from SKILL.md "Official sources, in short", or the matching section of `sources-officielles.md`). Keep each prompt to **its own lot**: only its claims, their context line, its site list and the template. Don't paste the course, the other lots, or the skill files.

**Model**: start every subagent, the contre-vérificateur included, on Sonnet 5.6 (`model: "sonnet"`). If the tool offers no model choice, use the default and say so in one line.

## Step 3 bis: One last grouped request

When all the vérificateurs have answered, collect every reference they could not find (❓ with a reference to look up). If OpenLegi still answers, send them the same way: grouped, 10 numbers at most per request. Settle those claims yourself from the texts. If your verdict is ⚠️ or ❌, the claim goes to the contre-vérificateur in Step 4 like the others, with the text. Never one request per subagent.

## Step 4: Contre-vérification of ⚠️ and ❌

The professor's notes are what the student is graded on, so a false alarm is costly. Collect every claim marked ⚠️ or ❌, by a vérificateur or by you in Step 3 bis, and send them to **one** contre-vérificateur, with the same template, but:

- give only the claims (quoted) and their context, **not** the first verdict, comment or link;
- give it the official texts you already obtained for these claims, without your reading of them.

Then compare:

| 1st verdict | Contre-vérif | Final verdict |
|---|---|---|
| ⚠️ or ❌ | same | Keep it |
| ⚠️ | ❌, or ❌ → ⚠️ | ⚠️, and mention both readings in the comment |
| ⚠️ or ❌ | ✅ | Open both sources yourself and decide. Keep the 1st verdict if its official source, read now, shows the problem (renumbered, modified, repealed, or wording that changes the rule); take ✅ if it doesn't. ❓ « avis divergents » only if neither source can be opened, then recommend asking the professor |
| any | ❓ | Keep the 1st verdict, note that the re-check found no source |

Skip this step if there are no ⚠️ or ❌, or if no official source can be reached (say so in the report).

## Step 5: Check and merge

Before writing the report:

1. **Links**: keep a link only if it appears in the subagent's tool results or is a Légifrance search link (`https://www.legifrance.gouv.fr/search/all?query=…`). If a row has a link you can't trace, or a LEGIARTI / JURITEXT identifier that looks made up, downgrade the verdict to ❓ and replace the link with a Légifrance search link.
2. **Quotes**: check that column "Affirmation" is still the exact original quote (copy it from your Step 1 list, not from the subagent's answer).
3. **Missing rows**: if a subagent skipped a claim or failed, check it yourself or mark it ❓ « non traité ».
4. Write the report in the format of `verification.md` §4. Add one line at the end: « Vérification faite par N vérificateurs en parallèle, contre-vérification de M points ; routes utilisées : … ; routes bloquées : … ».

Don't tell the student about lots, subagents, « première vérification » or « contre-vérification » beyond that line: they want the table. Never mark ❓ a claim that an official source you opened confirms.
