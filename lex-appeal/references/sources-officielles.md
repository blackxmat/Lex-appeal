# Sources officielles françaises (et européennes)

Use these as **proof**. Other sites can help you find a reference, but cite one of these. Read only the section you need.

## Table of contents
1. Textes (codes, lois, décrets)
2. Jurisprudence
3. Explications officielles (grand public, pédagogiques)
4. Finance, fiscalité, comptabilité, économie
5. Droit européen et international
6. Search patterns
7. Pitfalls

---

## 1. Textes

| Site | What it has | Notes |
|---|---|---|
| **legifrance.gouv.fr** | All codes (Code civil, Code de commerce, CMF, CGI, Code du travail…), lois, ordonnances, décrets, Journal officiel (JORF), Constitution de 1958 | Each article page shows: version en vigueur, dates of each version, "Modifié par…", "Abrogé par…". Always read this status. |
| legifrance.gouv.fr → Constitution | Constitution du 4 octobre 1958, DDHC 1789, Préambule 1946, Charte de l'environnement | The *bloc de constitutionnalité* |
| assemblee-nationale.fr, senat.fr | Travaux parlementaires, dossiers législatifs, rapports | For the history and purpose of a law |

## 2. Jurisprudence

| Court | Where | Citation style |
|---|---|---|
| Cour de cassation | legifrance.gouv.fr (Juri), courdecassation.fr (Judilibre search) | Cass. civ. 1re, 12 mars 2020, n° 18-xx.xxx (or Cass. com., Cass. soc., Cass. crim., Cass. ch. mixte, Cass. ass. plén.) |
| Conseil d'État | legifrance.gouv.fr (Admin), conseil-etat.fr (ArianeWeb) | CE, Ass., 20 oct. 1989, *Nicolo*, n° 108243 |
| Conseil constitutionnel | conseil-constitutionnel.fr | Cons. const., déc. n° 71-44 DC du 16 juill. 1971 ; QPC: n° 2010-xx QPC |
| Tribunal des conflits | legifrance.gouv.fr, tribunal-conflits.fr | T. confl., 8 févr. 1873, *Blanco* |
| Cours d'appel, tribunaux | Judilibre (partial coverage) | Less often needed in L1 |

Famous *grands arrêts* (Blanco, Nicolo, Jacques Vabre, Perruche, Desmares, Jand'heur, Franck…) are often only partially online with full text for old decisions. If you can't find the official text, cite the reference and say the full text was not found online.

## 3. Explications officielles

| Site | Use for |
|---|---|
| **vie-publique.fr** (DILA) | Fiches pédagogiques on institutions, Constitution, sources du droit, budget de l'État, finances publiques. Excellent for L1 introductions. |
| **service-public.fr** | Practical rules explained simply, with links to the texts (contrats, famille, consommation, travail, impôts) |
| justice.fr, justice.gouv.fr | Organisation judiciaire, procédures |
| gouvernement.fr, elysee.fr | Institutions, actualité des réformes |

## 4. Finance, fiscalité, comptabilité, économie

| Site | What it has |
|---|---|
| **economie.gouv.fr** | Ministère de l'Économie: fiches, réglementation, DGFiP, DGCCRF, Trésor |
| **impots.gouv.fr** et **bofip.impots.gouv.fr** | Doctrine fiscale officielle (BOFiP-Impôts), barèmes, taux en vigueur |
| **amf-france.org** | Autorité des marchés financiers: règlement général, marchés, produits financiers, épargne |
| **banque-france.fr** | Politique monétaire, statistiques, taux, éducation financière (mesquestionsdargent.fr) |
| **acpr.banque-france.fr** | Supervision banques et assurances |
| **anc.gouv.fr** | Autorité des normes comptables: Plan comptable général (PCG, règlement ANC n° 2014-03 modifié) |
| **insee.fr** | Statistiques officielles (PIB, inflation, chômage), définitions des concepts économiques |
| **ccomptes.fr** | Cour des comptes: rapports sur les finances publiques |
| budget.gouv.fr | Lois de finances, LOLF |
| ecb.europa.eu | BCE: taux directeurs, politique monétaire de la zone euro |

Figures (taux, barèmes, plafonds, SMIC, PIB) change every year: always give the year and the page you took it from.

## 5. Droit européen et international

| Site | What it has |
|---|---|
| eur-lex.europa.eu | Traités (TUE, TFUE), règlements, directives, arrêts CJUE |
| curia.europa.eu | Jurisprudence de la CJUE |
| hudoc.echr.coe.int | Jurisprudence de la CEDH |
| conventions.coe.int | Convention EDH and other Council of Europe treaties |

## 6. Search patterns

**With Legal Data Hunter** (preferred when connected): use `resolve_reference` when you already have a citation, `search` for a notion, then `get_document` to read the text you'll quote. It covers Légifrance codes and case law with status and dates. The free plan has a small daily quota: don't spend it on facts you're sure of.

**With web search:**

With a web search tool, restrict to the official domain and use exact quotes:

- Article of a code: `site:legifrance.gouv.fr "Article 1240" "Code civil"`
- Text of a law: `site:legifrance.gouv.fr "ordonnance n° 2016-131"`
- Case: `site:legifrance.gouv.fr "18-12.345"` or `site:courdecassation.fr "responsabilité du fait des choses" 2020`
- Constitutional decision: `site:conseil-constitutionnel.fr "71-44 DC"`
- Explanation: `site:vie-publique.fr "hiérarchie des normes"`
- Tax doctrine: `site:bofip.impots.gouv.fr "BOI-IR"` + keyword
- Accounting: `site:anc.gouv.fr "plan comptable général"`

Légifrance's own search page (fine to link to when the article page itself couldn't be opened):
`https://www.legifrance.gouv.fr/search/all?query=<mots-clés encodés>`

Then **open the page** and read the text. Quote it exactly, between « guillemets ».

## 7. Pitfalls

- **Légifrance blocks automated access**: direct page loads often return HTTP 403. Follow the fallback order in SKILL.md ("Official sources, in short", point 5) instead of retrying.

- **Renumbering (renumérotation)**: the 2016 contract-law reform (ordonnance n° 2016-131, ratified by loi n° 2018-287) moved many articles of the Code civil: ex-1134 → 1103/1104/1193, ex-1382/1383/1384 → 1240/1241/1242, ex-1108 → 1128, etc. Lecture notes and older cases still use old numbers. Flag both numbers.
- **Abrogated or modified articles**: a snippet from search results may show an old version.
- **Code de commerce vs Code monétaire et financier (CMF)** for banking and market rules; **CGI** for tax.
- **Draft laws (projets / propositions de loi)** are not law until promulgated and published in the JORF.
- **Same name, different courts**: "arrêt Jand'heur" exists as Cass. civ. 1925 and Cass. ch. réunies 1930; give the right one.
