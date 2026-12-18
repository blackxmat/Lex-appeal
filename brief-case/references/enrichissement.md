# Mode Enrichir : what to add, and how

The goal is notes the student can revise from: the professor's course stays exactly as written, and each addition answers "where does this come from?" or "what does this word mean?".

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

- `**➕ Article**` – text of a legal provision
- `**➕ Jurisprudence**` – a decision
- `**➕ Définition**` – a technical term explained (term kept in bold)
- `**➕ Pour comprendre**` – an official explanation or example
- `**➕ Chiffre / formule**` – finance figure or formula, with year
- `**⚠️ Point à vérifier**` – possible error or outdated reference in the course (never fixed in the text itself)
- `**❓ Non vérifié**` – something useful you couldn't confirm with an official source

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
