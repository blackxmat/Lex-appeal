# Recherche par un seul agent, puis vérification et double vérification

Use this for every run of Mode 2 (alone, inside Mode 1 step 3, or inside Mode 5 for the *fond*). Three passes, always in this order:

| Pass | Who | Job |
|---|---|---|
| **1. Recherche** | **One** agent | Takes all the claims as input, makes the grouped requests, returns every official text with a proposed verdict |
| **2. Vérification** | You (the main session) | Check each claim against the text returned |
| **3. Double vérification** | You | Re-check every ⚠️ and ❌, and every link |

**Who is the one agent?** With fewer than 20 claims, or without a subagent tool: you. With 20 or more claims and a subagent tool (Agent / Task): **one single subagent**, the chercheur. Never two subagents (in a row or at once), never an agent team or teammate, never one per source type, chapter or claim, and no other agent to open a page.

## 1. Extract and number the claims

Follow `verification.md` §1. Read a long document in parts (SKILL.md, "Saving tokens"). Give each claim a number (C1, C2…) and quote it **exactly** as written, with its heading (the context changes the meaning: « art. 6 » in a chapter on the Constitution is not « art. 6 » of the Code civil).

## 2. Build the request list before any request

With code execution: `python3 scripts/reperer_references.py --requetes fichier.md` prints the OpenLegi calls to make, already grouped. Without it, group them by hand (`controle-references.md` §2): one call per code with all its article numbers (10 at most), one for all the pourvois (10 at most), one for each other reference. Add to the list any claim the script cannot see (a rate, a figure, an institution): those go to official web pages, not OpenLegi.

Also add, **inside the call of the same code**, the article numbers a claim needs without citing them, or cites wrongly (majority → 414 next to a cited 388; TVA → 278 CGI). Memory only picks the number to look up; the text returned decides.

The whole list is made **once**, from the whole document, before the first request.

## 3. Launch the chercheur (20+ claims)

Start it with the Agent tool: `model: "sonnet"` (if the tool offers no model choice, use the default and say so in one line), **no `name`, no `team_name`**, and not in the background if the tool offers the choice. A named or team agent opens in a separate pane and its result may never come back.

Then **wait for its result**. While waiting: no search, no OpenLegi call, no second agent, no `sleep` loop, no message to the student beyond one line saying the research is running. Its final report is the tool result or one hand-back message. If it fails to start or returns nothing, do pass 1 yourself; don't relaunch.

**One launch, one report, nothing after.** Never send the chercheur a second message (SendMessage or a follow-up): its answer would arrive later, out of order, and the report would stall. Once its report is back, settle what is missing or weak yourself (one official page each) or mark it ❓. No scheduled wake-up either.

Its prompt must contain everything (it has no memory of the conversation):

```text
Tu es le chercheur unique d'une vérification juridique pour un étudiant en licence de droit (France). Personne d'autre ne cherche : traite TOUT en un seul passage et rends tout d'un coup.

Affirmations (citées telles quelles, ne les reformule pas) :
C1 — [section : …] « … »
C2 — [section : …] « … »
…

Appels OpenLegi à passer, un par un, dans cet ordre, sans en ajouter ni les découper (jamais en parallèle) :
[liste de l'étape 2]

Règles :
- Charge l'outil OpenLegi, puis passe la liste. Coche chaque numéro demandé dans les réponses. Pour les numéros absents seulement, une dernière requête groupée (autres écritures ou autre code).
- Ensuite seulement, pour ce qu'OpenLegi n'a pas donné : recherche web sur les sites officiels [liste tirée de sources-officielles.md], page ouverte avant d'être citée. Légifrance en page web répond 403 : ne réessaie pas.
- Si OpenLegi annonce une limite : arrête ces appels, fais le reste par le web, puis, si l'attente annoncée est de 15 minutes au plus, attends et reprends la liste là où tu en étais. Sinon rends « appels restants : … ». Ne propose jamais de clé.
- Numéro, date, objet et état (en vigueur, modifié, abrogé, transféré) doivent tous correspondre. Un numéro a pu être réattribué (Code civil, 2016 : 1382 → 1240).
- Jamais ✅ de mémoire. N'invente aucun lien, identifiant, date ou numéro. Termes techniques intacts. Jamais Dalloz.

Verdicts proposés : ✅ Confirmé · ⚠️ À nuancer (règle juste aujourd'hui, référence fausse ou renumérotée, ou incomplet) · ❌ Inexact (règle fausse aujourd'hui) · ❓ Non vérifiable (aucune source officielle ouverte).

Réponds avec une ligne par affirmation, dans l'ordre, sans en sauter :
| # | Verdict proposé | Extrait officiel (≤ 40 mots) | Lien | Version / date de consultation | Route | Commentaire (≤ 30 mots) |
Puis : « Appels passés : N · appels restants : … · routes bloquées : … ».
```

Keep in the prompt only the claims, their context line, the call list and these rules: never the course itself or the skill files.

## 4. Vérification

For each claim, compare the **claim** with the official **extract** yourself; the chercheur's verdict is a proposal, not the answer. Copy the claim from your list of pass 1, not from the report. A missing row, or an extract that doesn't settle the claim: ❓, or open that one official page yourself (no new OpenLegi call for a reference already answered).

## 5. Double vérification

- **Every ⚠️ and ❌**: start again from the claim alone, search by **subject** in the texts already obtained, decide, then compare with the first verdict (`controle-references.md` §6). The professor's notes are what the student is graded on: a false alarm is costly.
- **Every link**: keep it only if it appears in a tool result of this run, or is a Légifrance search link (`https://www.legifrance.gouv.fr/search/all?query=…`). Otherwise ❓ and a search link. Same for a LEGIARTI / JURITEXT identifier that looks made up.
- Every claim of the list has exactly one row.

## 6. Report

Format of `verification.md` §4. End with one line: « Recherche faite par un seul agent en N appels OpenLegi, puis double vérification de M points ; routes utilisées : … ; bloquées : … ». If calls remain because of the limit, list those claims as ❓ « à reprendre » and add: « Écrivez "reprends" dans quelques minutes : je ne referai que les recherches manquantes. » Keep the remaining calls so you can run exactly those later.
