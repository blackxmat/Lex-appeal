# Mode 1 : Enrichir (add-only enrichment)

The goal is notes the student can revise from: the professor's course stays exactly as written, and each addition answers "where does this come from?" or "what does this word mean?".

## Steps

1. Get the notes as text. For `.docx`, `.pdf` or images, extract the text to a file first and say if anything couldn't be read (tables, handwriting). Work on a copy; never overwrite the original. If the student asks for one chapter of a long file, enrich only that chapter.
2. Go through the notes in order. For each notion, decide what would help without changing the course (see "What to add").
3. Verify each addition with an official source (Rule 3) before writing it. With 20 or more additions and a subagent tool, verify them as a batch (`verificateurs.md`); otherwise one by one.
4. Insert addition blocks after the relevant paragraph, only where they help understanding or the exam.
5. Save as a new file, e.g. `NOM-DU-COURS_enrichi.md`, next to the original or where the student asks. Don't paste the file in the reply.
6. Run the check script and report the result:
   ```bash
   python3 scripts/verifier_ajouts.py notes_originales.md notes_enrichies.md
   ```
   It strips every `<!-- ajout:debut -->…<!-- ajout:fin -->` block and compares the rest word for word with the original (blank lines around blocks ignored). It prints `OK` or the lines that differ. If it reports a difference, restore the original wording in **your** file and rerun; never edit the original.
7. Reply in at most 5 lines: file path, number of additions, number of ⚠️ points à vérifier, passages you couldn't source, check-script result, routes used/blocked.

If the student wants Word, produce the `.docx` with the same content, additions in a distinct style (colored text or shaded box), and keep the `.md` for the check script.

## What to add (in order of usefulness)

1. **The exact text of an article** the course mentions or relies on, quoted from Légifrance, with its status (en vigueur, modifié, ancien numéro).
2. **The leading case (arrêt de principe)** behind a rule the course states: court, date, number, name if it has one, and the rule in one sentence.
3. **Reforms and renumbering**: if a rule moved or changed (2016 contract reform, 2008 constitutional revision, recent finance laws), say when and how. Use a ⚠️ block when the course's reference is outdated.
4. **Definitions of technical terms** the first time they appear, keeping the term itself (see Rule 2 in SKILL.md).
5. **Official explanations** (vie-publique.fr, service-public.fr, economie.gouv.fr) that clarify a hard passage.
6. **For finance and economics**: the formula behind a concept, the current official figure with its year (taux directeur, taux d'inflation INSEE, barème IR), the PCG account number for an accounting entry.

## What not to add

- Opinions, doctrinal debates presented as fact, or "the professor should have said…".
- A block for every line. Aim for additions where the student would otherwise need to open a textbook. A 10-page chapter usually needs something like 10 to 30 additions, not 100.
- Rewritten versions of the professor's paragraphs, even labelled as additions. An addition brings new information; it doesn't reformulate.
- Content from the student's other notes unless they ask.

## Block types

Use the same markers for every block so the check script can find them:

```markdown
<!-- ajout:debut -->
> **➕ Ajout** : …
> Source : …
<!-- ajout:fin -->
```

Labels to put after the ➕ / ⚠️ symbol, so the student can scan:

- `**➕ Article**`: text of a legal provision
- `**➕ Jurisprudence**`: a decision
- `**➕ Doctrine**` / `**➕ Commentaire institutionnel**`: only if asked (`doctrine.md`)
- `**➕ Définition**`: a technical term explained (term kept in bold)
- `**➕ Pour comprendre**`: an official explanation or example
- `**➕ Chiffre / formule**`: finance figure or formula, with year
- `**⚠️ Point à vérifier**`: possible error or outdated reference in the course (never fixed in the text itself)
- `**❓ Non vérifié**`: something useful you couldn't confirm with an official source

## Placement

- Right after the paragraph, list or heading the addition relates to. Never inside a sentence or inside a list item of the professor's text.
- If the course has a heading and no text below it, put the block after the heading.
- Blank line before `<!-- ajout:debut -->` and after `<!-- ajout:fin -->` (the check script ignores these blank lines).

## Example

Original (professor):

```markdown
## B. La force obligatoire du contrat

Le contrat est la loi des parties (art. 1134). Le juge ne peut pas le modifier, même en cas de changement de circonstances (arrêt Canal de Craponne).
```

Enriched:

```markdown
## B. La force obligatoire du contrat

Le contrat est la loi des parties (art. 1134). Le juge ne peut pas le modifier, même en cas de changement de circonstances (arrêt Canal de Craponne).

<!-- ajout:debut -->
> **⚠️ Point à vérifier** : l'article 1134 cité correspond à la numérotation antérieure au 1er octobre 2016. Le principe figure aujourd'hui à l'**article 1103** du Code civil : « Les contrats légalement formés tiennent lieu de loi à ceux qui les ont faits. »
> Source : Légifrance, art. 1103 C. civ., version en vigueur (lien consulté le JJ/MM/AAAA)
<!-- ajout:fin -->

<!-- ajout:debut -->
> **⚠️ Point à vérifier** : la solution de l'arrêt *Canal de Craponne* (Cass. civ., 6 mars 1876) a été écartée par la réforme : l'**article 1195** du Code civil permet désormais la **révision pour imprévision** par le juge, à certaines conditions. Le cours peut présenter l'état du droit antérieur ou ancien ; à confirmer avec le professeur.
> Source : Légifrance, art. 1195 C. civ.
<!-- ajout:fin -->
```

Note how "art. 1134" and "arrêt Canal de Craponne" stay untouched in the professor's sentence, and the technical terms (*force obligatoire*, *révision pour imprévision*) are kept and highlighted, not replaced.
