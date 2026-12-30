# Free doctrine and commentary

Read this only when the student asks for doctrine or a commentary, or a commentaire / dissertation needs one. Keep it short: 1 or 2 pieces that fit the question, not a bibliography.

## Sources that open (tested 12/2026)

| Source | What it is | Search |
|---|---|---|
| **Titre VII**, revue du Conseil constitutionnel | **Doctrine** signed by professors (droit constitutionnel, and QPC in civil, penal, admin law) | `site:conseil-constitutionnel.fr/publications/titre-vii <thème>` |
| **RDLF**, Revue des droits et libertés fondamentaux (revuedlf.com) | **Doctrine** by academics, including droit civil, seen through fundamental rights. Give the year: an article on contracts or liability may predate a reform | `site:revuedlf.com <thème>` |
| **Commentaire** of a QPC / DC decision (conseil-constitutionnel.fr) | **Commentaire officiel** by the institution, not an author's opinion | `site:conseil-constitutionnel.fr commentaire <numéro>` |
| conseil-etat.fr: *Les grandes décisions*, discours et contributions | **Commentaire institutionnel** (give the speaker and office for a speech) | `site:conseil-etat.fr <arrêt ou thème>` |
| courdecassation.fr: actualités, communiqués, Recueil des études, rapport annuel | **Commentaire institutionnel**; many pages and old PDFs don't open | `site:courdecassation.fr communiqué <thème>` |

In droit civil there is little author doctrine that can be read for free. Say so rather than fill the gap, and point to the manuals and the faculty library.

## Why a text says what it says (not doctrine)

For a reform, especially in droit civil, these explain the choices. Label them **Explication officielle** and name the author.

- **Rapport au Président de la République** on an ordonnance (for contracts: n° 2016-131): OpenLegi `recherche_journal_officiel`, `champ="TITLE"`, « Rapport au Président … ordonnance n° … », or the Légifrance link it returns.
- **Parliamentary reports** on the bill (senat.fr, assemblee-nationale.fr): `site:senat.fr rapport commission des lois <texte>`. They can differ from the final law: check the article in force.

These pages are long: read only the part on the article asked about.

## Links to read, not to quote

**HAL** (hal.science) and **OpenEdition** (journals.openedition.org) hold free articles and theses, but their pages block automated reading. Don't retry and don't work around it. If a search result matches, give it as « 📖 À lire toi-même » with the title and link exactly as the search or the API shows them, no author or date they don't show, and no claim about what it says. If the student gives you the file, use it like any other document.

**With a shell that has network** (Claude Code), HAL's official API gives exact title, author, journal and year, so add them to the « à lire » line. One query per question, short legal keywords only; if it is refused, fall back to web search:

```bash
curl -sG https://api.archives-ouvertes.fr/search/ --data-urlencode 'q="manquement contractuel" tiers' --data 'fq=domain_s:*shs.droit*&fl=title_s,authFullName_s,producedDateY_i,journalTitle_s,uri_s&rows=4&wt=json'
```

In claude.ai, web fetch refuses this address: don't retry. The metadata proves the piece exists, not what it says.

Same for conclusions of a rapporteur public on ArianeWeb: « pas libres de droits », so quote one short sentence at most, with name and date.

## Rules

- Open the page before using it (the two sources above excepted: link only).
- Label every use **Doctrine** (author's opinion), **Commentaire institutionnel** or **Explication officielle**, with author or institution, title, date, link:
  > **➕ Doctrine** : [idea in one or two lines, attributed: « Selon X, … »]
  > Source : X, « Titre », *Titre VII*, n° 8, avril 2022, [lien] (consulté le JJ/MM/AAAA)
- Never present it as the law, and never mark a legal claim ✅ on doctrine or commentary alone: the text or the decision proves the rule.
- Quote briefly. Never Dalloz, Lexis or Lextenso.
