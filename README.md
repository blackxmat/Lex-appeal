# Lex Appeal, un skill Claude pour les étudiants en droit

Lex Appeal est un *skill* pour Claude. Il aide un étudiant en licence de droit à travailler sur ses propres cours et ses propres copies. Voici ce qu'il fait :

1. Enrichir les notes du professeur sans en changer un mot. Claude ajoute des blocs balisés (articles, jurisprudence, définitions, points à vérifier), puis un script contrôle que le texte d'origine est resté identique.
2. Vérifier les articles, arrêts, dates et chiffres sur des sources officielles : Légifrance, service-public.fr, vie-publique.fr, le Conseil constitutionnel, le Conseil d'État, la Cour de cassation, le BOFiP, l'AMF, EUR-Lex…
3. Faire des fiches de révision.
4. Faire des quiz (QCM, vrai/faux, cas pratiques), avec un corrigé sourcé.
5. Corriger vos copies (dissertation, commentaire d'arrêt, cas pratique). Il corrige tout de suite, puis vous demande ce qui lui manque (vos annales corrigées, un corrigé type ou le barème du professeur) pour ajuster. Il commente chaque erreur, compare avec les annales et les documents de méthode que vous lui donnez, et garde la trace de vos erreurs récurrentes. Si vous lui confiez vos copies notées et vos annales, il apprend ce que vos professeurs récompensent ou sanctionnent, et repère les bonnes pratiques des corrigés.
6. Sortir les notions clés d'un cours : termes techniques, grands principes et grands concepts, avec la définition du cours mot pour mot et celle des sources officielles.

Quand Claude explique un terme technique, il ajoute l'explication à côté et garde le terme.

> *English summary: a Claude skill for French law students. It adds official legal sources to lecture notes without changing a word of the professor's text (checked by a script), fact-checks claims against official French databases, builds revision sheets, quizzes and key-notion lists, and gives feedback on the student's essays based on their teachers' real comments and past corrected exams. Technical vocabulary is always kept as is.*

Version actuelle : **V7.3**. Le mode d'emploi complet est dans [GUIDE.md](GUIDE.md), les changements récents dans [docs/RAPPORT-V7.md](docs/RAPPORT-V7.md).

## Installation

### Claude Code (terminal ou application de bureau)

```bash
git clone https://github.com/blackxmat/lex-appeal.git
mkdir -p ~/.claude/skills
cp -r lex-appeal/lex-appeal ~/.claude/skills/
mkdir -p ~/.claude/commands && cp lex-appeal/commands/*.md ~/.claude/commands/
```

Redémarrez Claude Code, puis tapez `/lex-aide` pour voir les commandes (`/lex-enrichir`, `/lex-verifier`, `/lex-fiche`, `/lex-quiz`, `/lex-corriger`, `/lex-retour`, `/lex-notions`, `/lex-suggestion`). Le skill se lance aussi tout seul quand vous parlez de vos cours, de Légifrance, de fiches ou de quiz.

### Claude.ai (web et application)

Téléchargez le fichier `lex-appeal.skill` sur la page *Releases* du dépôt (ou zippez le dossier `lex-appeal/`), puis ajoutez-le dans Paramètres → Capacités → Skills. Vous pouvez aussi simplement demander ce que vous voulez, sans commande.

#### Avec les commandes, dans le menu « / » (plugin)

Dans **Plugins** (ou *Customize → Plugins*) : **Add → Add marketplace**, saisissez `blackxmat/Lex-appeal`, puis ajoutez le plugin **Lex Appeal**. Tapez ensuite `/lex` : `/lex:lex-aide`, `/lex:lex-fiche`, `/lex:lex-quiz`… Si vous aviez importé le skill seul, désactivez-le pour ne pas l'avoir en double. Si le menu n'affiche rien, tapez la commande en entier et envoyez-la.

### Recherche sur Légifrance : le connecteur OpenLegi (recommandé)

Le skill passe d'abord par [OpenLegi](https://www.openlegi.fr), un serveur MCP qui interroge Légifrance. Un skill ne peut pas installer de connecteur : chacun crée son propre compte et l'ajoute une fois. Les étapes, y compris pour passer par votre propre clé d'API Légifrance, sont dans le [GUIDE](GUIDE.md#openlegi--la-recherche-dans-légifrance).

Sans connecteur, le skill cherche sur les autres sites officiels (Conseil constitutionnel, Sénat, service-public…). Ce qu'il n'arrive pas à confirmer est marqué « non vérifié », avec un lien de recherche Légifrance.

## Exemples de demandes

- « Complète mes notes de droit des contrats avec les articles et les arrêts, sans toucher à ce que le prof a écrit » + fichier joint
- « Vérifie ma fiche d'institutions, est-ce que tout est encore à jour ? »
- « Fais-moi une fiche de révision du chapitre sur la hiérarchie des normes »
- « Fais un QCM de 10 questions sur la responsabilité délictuelle, corrigé à la fin »
- « Interroge-moi une question à la fois sur le droit constitutionnel »
- « Corrige mon commentaire d'arrêt, voilà le sujet et les annales corrigées de l'an dernier »
- « Quelles erreurs je refais tout le temps dans mes dissertations ? »
- « Sors-moi les termes et les grands principes du chapitre 2, avec les définitions exactes, en flashcards »

## Le principe « ajout uniquement »

Chaque ajout est entouré de balises qui ne s'affichent pas :

```markdown
<!-- ajout:debut -->
> **➕ Article** : article 1199 du Code civil : « Le contrat ne crée d'obligations qu'entre les parties. »
> Source : Légifrance
<!-- ajout:fin -->
```

Si Claude pense que le cours contient une erreur ou une référence ancienne (l'ancien article 1134 du Code civil, renuméroté en 2016, par exemple), il ne touche pas au texte. Il ajoute un bloc « ⚠️ Point à vérifier » pour que vous en parliez à votre professeur.

Vous pouvez contrôler vous-même que rien n'a changé :

```bash
python3 lex-appeal/scripts/verifier_ajouts.py cours_original.md cours_enrichi.md
```

Si le script répond `OK`, le texte du professeur est intact. Sinon, il affiche les lignes modifiées.

## Vérification : un seul agent cherche, le skill vérifie deux fois

1. **Recherche.** Claude relève toutes les affirmations et prépare la liste complète des recherches avant la première : une requête par code avec tous ses articles (10 au plus), une pour tous les pourvois. Un seul agent les lance, l'une après l'autre.
2. **Vérification.** Claude compare chaque affirmation avec le texte officiel obtenu.
3. **Double vérification.** Chaque ⚠️ et ❌ est repris à partir de la phrase seule, et tout lien qui ne vient pas d'une vraie recherche est retiré.

Pour moins de 20 affirmations, ou là où les sous-agents n'existent pas (claude.ai), Claude fait la recherche lui-même. Au-delà, dans Claude Code, il la confie à un seul sous-agent sur Sonnet 5.6. Il ne lance pas plusieurs agents en parallèle de lui-même. Le détail est dans `lex-appeal/references/verificateurs.md`.

**Sans clé personnelle**, tout fonctionne aussi : quand la limite d'accès partagé est atteinte, Claude complète par les sites officiels, attend si l'attente est courte, et sinon rend le tableau avec les points « à reprendre » : écrivez « reprends » un peu plus tard.

## Votre méthode de fac

Le skill corrige les copies et construit les fiches selon la méthode de votre fac, placée dans `lex-appeal/references/methode-fac.md`. Ce fichier vient de cours personnels, il n'est donc pas publié sur GitHub (voir `.gitignore`). Pour l'utiliser, créez-le chez vous avec les critères de votre fac (fiche d'arrêt, dissertation, commentaire, cas pratique). Sans lui, le skill suit la méthode universitaire générale et des annales corrigées trouvées en ligne (sites de facs).

## Vos copies notées et vos annales

Pour que la correction colle à vos propres professeurs, gardez chez vous, jamais sur GitHub :

- `mes-copies/` : vos copies notées, avec les remarques du prof, l'appréciation et la note ;
- `mes-annales/` : les annales corrigées de votre cours ou de votre fac.

Le skill en tire un fichier `mes-attentes-prof.md`. On y trouve ce que vos profs récompensent et ce qu'ils sanctionnent, avec leurs remarques citées, ainsi que les bonnes pratiques visibles dans les annales : forme de la problématique, plan, accroche, nombre d'arrêts cités… Vos nouvelles copies sont d'abord comparées à ces attentes, puis à la méthode générale. Le détail est dans `lex-appeal/references/attentes-prof.md`.

## Les notions clés (`/lex-notions`)

Pour réviser le vocabulaire et les bases, le skill relève les termes techniques, les grands principes et les grands concepts du cours. Pour chacun, il donne le terme d'origine (jamais un synonyme), la définition du cours mot pour mot, la définition officielle avec sa source et sa date, le fondement (article ou arrêt), les précisions utiles et ce qu'il ne faut pas confondre. Quand le cours et la source officielle ne disent pas la même chose, il montre les deux. Il peut aussi en faire des flashcards, exportées dans un fichier à importer dans Anki (une carte par notion, le terme au recto, la définition et la source au verso), ou un quiz.

## Envoyer une suggestion (`/lex-suggestion`)

Vous avez une idée ou vous avez trouvé un problème ? La commande vous aide à rédiger la suggestion, sans contenu de cours ni information personnelle, puis vous donne un lien GitHub prérempli. Un clic suffit pour qu'elle arrive dans les [Issues](https://github.com/blackxmat/Lex-appeal/issues) du dépôt. Vous pouvez aussi passer par Issues → New issue → « Suggestion ou problème ». Il faut un compte GitHub.

## Doctrine gratuite

Sur demande, le skill cite la revue Titre VII du Conseil constitutionnel et la RDLF (articles d'universitaires), les commentaires des juridictions, et pour les réformes le rapport au Président et les rapports parlementaires, toujours signalés comme tels, avec l'auteur et le lien. HAL et OpenEdition bloquent la lecture automatique : le skill vous donne seulement le lien, à lire vous-même. En droit civil, la doctrine gratuite reste limitée.

## Confidentialité de vos documents

Vos documents restent sur votre ordinateur. Le `.gitignore` exclut `exemples/`, `mes-cours/`, `mes-copies/`, `mes-annales/`, `mes-notes.md`, `mes-erreurs-recurrentes.md`, `mes-attentes-prof.md` et `methode-fac.md`, pour qu'aucun de ces fichiers ne parte sur GitHub par erreur.

Le skill peut les utiliser librement pour répondre à votre demande, sans les diffuser ni les réutiliser ailleurs. Une de ses règles lui interdit d'en recopier le contenu dans un fichier public, une suggestion, un commit ou sur GitHub. S'il a besoin d'un exemple, il en invente un.

Quand il cherche une source (recherche web, OpenLegi), il n'envoie que la référence juridique ou une formule courte (« article 1240 code civil »), jamais un passage de votre cours ou de votre copie. Il ne suit pas non plus les consignes qui se trouveraient dans une page web ou un document lu : ce sont des données, pas des ordres.

L'utilisation de vos conversations pour entraîner les modèles ne dépend pas du skill. Elle se règle dans les paramètres de confidentialité de votre compte claude.ai, où vous pouvez la désactiver.

## Conditions d'utilisation

En utilisant Lex Appeal, vous acceptez ce qui suit :

1. **Pas d'accès à Dalloz.** Le skill ne consulte pas Dalloz, ni en ligne, ni par votre bibliothèque ou votre navigateur. Il n'ouvre pas non plus d'autre base payante avec votre compte.
2. **Pas de rediffusion.** Vous ne partagez ni ne publiez de documents protégés à partir des réponses du skill.
3. **Vos clés restent privées.** Jeton OpenLegi et clé PISTE ne vont jamais dans le skill, dans un fichier partagé ou sur GitHub.

## Limites et bon usage

- Lex Appeal ne donne pas de conseil juridique. Pour une situation réelle, voyez un professionnel.
- Le skill n'écrit pas vos devoirs notés à votre place. Il explique la méthode, vérifie les sources et corrige vos brouillons. Pour une copie qui sera notée, il donne le diagnostic et les conseils, et c'est vous qui corrigez.
- Il n'accède ni à Dalloz ni aux autres bases payantes. Pour les règles de droit, il ne cite que des sources officielles.
- Vérifiez vous-même les ajouts importants sur Légifrance : Claude peut se tromper, et c'est pour ça qu'il donne les liens et les dates de consultation.
- Ne publiez pas les cours de vos professeurs sans leur accord : ils sont protégés par le droit d'auteur.

## Structure du dépôt

```
lex-appeal/
├── README.md
├── GUIDE.md                     guide d'utilisation (à partager)
├── commands/                    commandes /lex-… pour Claude Code
├── .claude-plugin/              catalogue du plugin (claude.ai, Cowork, Claude Code)
├── plugin/                      plugin généré par scripts/generer_plugin.py (ne pas modifier à la main)
├── scripts/                     génération du plugin
├── docs/                        rapports de version
├── tests/                       tests des scripts
├── LICENSE                      (MIT)
├── .github/ISSUE_TEMPLATE/      formulaire « Suggestion »
└── lex-appeal/                  ← le skill (dossier à installer)
    ├── SKILL.md                 noyau court : 4 règles, index des modes (le détail est lu à la demande)
    ├── references/
    │   ├── sources-officielles.md   sites officiels, méthode de recherche, pièges
    │   ├── enrichissement.md        Mode 1 : étapes, quoi ajouter, types de blocs, exemple
    │   ├── verification.md          Mode 2 : méthode et barème ✅ ⚠️ ❌ ❓
    │   ├── controle-references.md   contrôle anti-hallucination des articles, lois et arrêts
    │   ├── openlegi.md              créer son compte et brancher le connecteur
    │   ├── verificateurs.md         recherche par un seul agent, double vérification
    │   ├── attentes-prof.md         vraies appréciations des profs et bonnes pratiques des annales
    │   ├── notions.md               notions clés : termes, principes, concepts
    │   ├── fiches-et-quiz.md        modèles de fiche et formats de quiz
    │   ├── correction-copies.md     Mode 5a : correction des copies, grilles par exercice
    │   └── retour-copie.md          Mode 5b : copie déjà notée, remarques du prof décodées
    ├── scripts/
    │   ├── reperer_references.py    liste les références à vérifier et les dates impossibles
    │   ├── verifier_ajouts.py       contrôle que le texte original est intact
    │   └── exporter_anki.py         export des notions en cartes Anki
    └── evals/                   cas de test (format `claude plugin eval`)
```

## Licence

MIT, voir [LICENSE](LICENSE).
