# ⚖️ Lex Appeal · Claude skill for French law students

Un *skill* pour Claude qui aide un étudiant en licence de droit à travailler sur **ses propres cours** :

1. **Enrichir** les notes du professeur **sans jamais les modifier** : Claude ajoute seulement des blocs balisés (articles de loi, jurisprudence, définitions, points à vérifier), et un script vérifie que le texte original est resté identique mot pour mot.
2. **Vérifier** l'exactitude des informations (articles, arrêts, dates, chiffres) sur des **sources officielles** : Légifrance, service-public.fr, vie-publique.fr, Conseil constitutionnel, Conseil d'État, Cour de cassation, BOFiP, AMF, Banque de France, ANC, INSEE, EUR-Lex…
3. Faire des **fiches de révision**.
4. Faire des **quiz** (QCM, vrai/faux, cas pratiques, exercices chiffrés) avec corrigé sourcé.
5. **Corriger vos copies** (dissertation, commentaire d'arrêt, cas pratique, exercice de finance) : conseils sur chaque erreur, comparaison avec vos **annales corrigées** et les documents de méthode (par exemple Dalloz) que vous fournissez, et suivi de vos erreurs récurrentes. Avant de corriger, le skill vous demande si vous avez des annales corrigées, un corrigé type ou le barème du professeur. Si vous lui confiez vos **copies notées** et vos **annales**, il apprend ce que vos professeurs valorisent et sanctionnent vraiment, et relève les bonnes pratiques visibles dans les corrigés.
6. Sortir les **notions clés** : termes techniques, grands principes et grands concepts, avec la définition du cours mot pour mot et la définition des sources officielles.

Dans tous les modes, **les termes techniques sont conservés tels quels** : s'ils sont expliqués, l'explication est ajoutée à côté, le terme n'est jamais remplacé.

> *English summary: a Claude skill for French law & finance students. It enriches lecture notes by adding official legal sources without changing a word of the professor's text (verified by a script), fact-checks claims against official French government databases, and builds revision sheets and quizzes, and gives feedback on the student's essays using past corrected exams and method guides, while keeping technical vocabulary intact.*

---

## Installation

### Claude Code (terminal ou application de bureau)

```bash
git clone https://github.com/<votre-compte>/lex-appeal.git
cp -r lex-appeal/lex-appeal ~/.claude/skills/
mkdir -p ~/.claude/commands && cp lex-appeal/commands/*.md ~/.claude/commands/
```

Redémarrez Claude Code. Tapez `/lex-aide` pour voir les commandes (`/lex-enrichir`, `/lex-verifier`, `/lex-fiche`, `/lex-quiz`, `/lex-corriger`, `/lex-retour`, `/lex-notions`, `/lex-suggestion`). Le skill se déclenche aussi tout seul quand vous parlez de vos cours, de Légifrance, de fiches ou de quiz.

### Claude.ai (web / application)

Téléchargez le fichier `lex-appeal.skill` depuis la page *Releases* du dépôt (ou zippez le dossier `lex-appeal/`), puis ajoutez-le dans **Paramètres → Capacités → Skills**.

### Pour la recherche sur Légifrance : connectez Legal Data Hunter (recommandé)

Le skill utilise en priorité le connecteur **Legal Data Hunter** (serveur MCP, [legaldatahunter.com](https://legaldatahunter.com)), qui donne le texte officiel des codes et de la jurisprudence de Légifrance avec leur statut (en vigueur, abrogé) et leur date. Un skill ne peut pas installer un connecteur lui-même : il faut l'ajouter une fois.

- **claude.ai** : Paramètres → Connecteurs → ajoutez *Legal Data Hunter*.
- **Claude Code** : ajoutez-le comme serveur MCP (voir la documentation de Legal Data Hunter pour l'adresse du serveur).

L'offre gratuite a une limite quotidienne. Quand elle est atteinte, ou si le connecteur n'est pas installé, le skill passe à la recherche web sur les sites officiels (Conseil constitutionnel, Sénat, service-public…), car Légifrance bloque souvent l'accès automatique. Ce qu'il ne peut pas confirmer est marqué **non vérifié**, avec un lien de recherche Légifrance.

### Vérification en parallèle (sous-agents)

Pour un long document (8 affirmations ou plus), quand Claude peut lancer des sous-agents (Claude Code notamment), le skill répartit la vérification :

- **Claude, en chef d'orchestre**, relève chaque affirmation, citée telle quelle, et la range dans un lot selon le type de source : codes et lois, jurisprudence judiciaire, jurisprudence administrative et constitutionnelle, finance et fiscal (4 lots au maximum).
- **Un vérificateur par lot** travaille en parallèle des autres, avec les mêmes règles que le skill : sources officielles seulement, aucun lien inventé, termes techniques intacts, et sa part du quota Legal Data Hunter.
- **Un contre-vérificateur indépendant** revérifie chaque ⚠️ et ❌ sans voir le premier verdict. Si les deux avis divergent, le point passe en ❓, avec un conseil : demander au professeur. Le skill évite ainsi de signaler à tort une erreur dans le cours.
- **Un contrôle final** retire tout lien qui ne vient pas d'une vraie recherche.

Vous recevez le même tableau qu'avant, plus une ligne qui indique combien de vérificateurs ont travaillé. Pour un texte court, ou là où les sous-agents n'existent pas (claude.ai), la vérification se fait une affirmation après l'autre, comme avant. Détails : `lex-appeal/references/verificateurs.md`.

---

📘 **Mode d'emploi complet : [GUIDE.md](GUIDE.md)**

## Exemples de demandes

- « Complète mes notes de droit des contrats avec les articles et les arrêts, sans toucher à ce que le prof a écrit » + fichier joint
- « Vérifie ma fiche d'institutions, est-ce que tout est encore à jour ? »
- « Fais-moi une fiche de révision du chapitre sur la hiérarchie des normes »
- « Fais un QCM de 10 questions sur la responsabilité délictuelle, corrigé à la fin »
- « Interroge-moi une question à la fois sur la comptabilité générale, avec des écritures au journal »
- « Corrige mon commentaire d'arrêt, voilà le sujet et les annales corrigées de l'an dernier »
- « Quelles erreurs je refais tout le temps dans mes dissertations ? »
- « Sors-moi les termes et les grands principes du chapitre 2, avec les définitions exactes, en flashcards »

---

## Le principe « ajout uniquement »

Chaque ajout est entouré de balises invisibles à l'affichage :

```markdown
<!-- ajout:debut -->
> **➕ Article** : article 1199 du Code civil : « Le contrat ne crée d'obligations qu'entre les parties. »
> Source : Légifrance
<!-- ajout:fin -->
```

Si Claude pense que le cours contient une erreur ou une référence ancienne (par exemple l'ancien article 1134 du Code civil, renuméroté en 2016), il **ne corrige pas le texte** : il ajoute un bloc **⚠️ Point à vérifier** pour que vous puissiez en parler à votre professeur.

Vous pouvez vérifier vous-même que rien n'a été modifié :

```bash
python3 lex-appeal/scripts/verifier_ajouts.py cours_original.md cours_enrichi.md
```

Réponse `OK` = texte du professeur intact. Sinon, le script affiche les lignes modifiées.

---

## Structure du dépôt

```
lex-appeal/
├── README.md
├── GUIDE.md                     guide d'utilisation (à partager)
├── commands/                    commandes /lex-… pour Claude Code
├── LICENSE                      (MIT)
├── .github/ISSUE_TEMPLATE/      formulaire « Suggestion »
└── lex-appeal/                  ← le skill (dossier à installer)
    ├── SKILL.md                 instructions principales (5 modes, 3 règles)
    ├── references/
    │   ├── sources-officielles.md   sites officiels, méthode de recherche, pièges
    │   ├── enrichissement.md        quoi ajouter, types de blocs, exemple
    │   ├── verification.md          méthode et barème ✅ ⚠️ ❌ ❓
    │   ├── verificateurs.md         vérification en parallèle par sous-agents
    │   ├── attentes-prof.md         vraies appréciations des profs et bonnes pratiques des annales
    │   ├── notions.md               notions clés : termes, principes, concepts
    │   ├── fiches-et-quiz.md        modèles de fiche et formats de quiz
    │   └── correction-copies.md     correction des copies, grilles par exercice
    ├── scripts/
    │   └── verifier_ajouts.py       contrôle que le texte original est intact
    └── evals/                   cas de test (format `claude plugin eval`)
```

---

## Votre méthode de fac

Le skill corrige et construit les fiches selon **la méthode de votre fac**, placée dans `lex-appeal/references/methode-fac.md`. Ce fichier est tiré de cours personnels, il n'est donc **pas publié** sur GitHub (voir `.gitignore`). Pour l'utiliser chez vous, créez ce fichier avec les critères de méthode de votre propre fac (fiche d'arrêt, dissertation, commentaire, cas pratique). Sans ce fichier, le skill utilise la méthode universitaire générale et des annales corrigées trouvées en ligne (Dalloz Étudiant, sites de facs).

## Vos copies notées et vos annales

Pour que la correction colle à **vos** professeurs, mettez chez vous (jamais sur GitHub) :

- `mes-copies/` : vos copies notées, avec les remarques du prof, l'appréciation et la note ;
- `mes-annales/` : les annales corrigées de votre cours ou de votre fac.

Le skill en tire un fichier `mes-attentes-prof.md` : ce que vos profs **valorisent**, ce qu'ils **sanctionnent** (avec leurs remarques citées) et les **bonnes pratiques visibles dans les annales** (forme de la problématique, plan, accroche, nombre d'arrêts cités…). Il vérifie ensuite vos nouvelles copies par rapport à ces attentes réelles, avant la méthode générale. Détails : `lex-appeal/references/attentes-prof.md`.

## Notions clés : `/lex-notions`

Pour réviser le vocabulaire et les fondamentaux : le skill relève les **termes techniques**, les **grands principes** et les **grands concepts** du cours. Pour chacun : le terme original (jamais de synonyme), la **définition du cours mot pour mot**, la **définition officielle** avec sa source et sa date, le fondement (article ou arrêt), les précisions et ce qu'il ne faut pas confondre. Si le cours et la source officielle diffèrent, les deux sont montrés. En option : flashcards (importables dans Anki) et quiz.

## Suggestions : `/lex-suggestion`

Une idée ou un problème ? La commande vous aide à rédiger la suggestion, **sans aucun contenu de cours ni information personnelle**, puis vous donne un lien GitHub prérempli : un clic, et elle arrive dans les [Issues](https://github.com/blackxmat/Lex-appeal/issues) du dépôt. Vous pouvez aussi passer directement par **Issues → New issue → Suggestion ou problème**. Il faut un compte GitHub.

## Confidentialité de vos documents

- **Vos documents restent chez vous.** Le `.gitignore` exclut `exemples/`, `mes-cours/`, `mes-copies/`, `mes-annales/`, `mes-notes.md`, `mes-erreurs-recurrentes.md`, `mes-attentes-prof.md` et `methode-fac.md`, pour qu'ils ne partent jamais sur GitHub par erreur.
- **Le skill les lit seulement.** Une règle du skill lui interdit de recopier leur contenu dans un fichier public, une suggestion, un commit ou GitHub ; pour un exemple, il en invente un.
- **L'entraînement des modèles ne dépend pas du skill.** C'est un réglage de votre compte claude.ai, dans les paramètres de confidentialité : désactivez l'option qui autorise l'utilisation de vos conversations pour améliorer Claude.

## Limites et bon usage

- **Ce n'est pas un conseil juridique.** Pour une situation réelle, consultez un professionnel.
- **Intégrité académique** : le skill n'écrit pas vos devoirs notés à votre place ; il explique la méthode, vérifie les sources et corrige vos brouillons. Pour une copie qui sera notée, il vous donne le diagnostic et les conseils, et c'est vous qui corrigez.
- **Dalloz et autres éditeurs** : le skill n'a pas accès aux bases payantes. Fournissez les documents de méthode ou annales auxquels vous avez accès (souvent via la bibliothèque universitaire / l'ENT). Pour les règles de droit, les preuves citées restent des sources officielles.
- **Vérifiez toujours** les ajouts importants vous-même sur Légifrance : Claude peut se tromper, d'où les liens et les dates de consultation.
- **Ne publiez pas les cours de vos professeurs** sur GitHub sans leur accord : ils sont protégés par le droit d'auteur. Le `.gitignore` exclut un dossier `mes-cours/` pour vous éviter de les envoyer par erreur.

## Licence

MIT, voir [LICENSE](LICENSE).
