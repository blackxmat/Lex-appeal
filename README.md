# droit-finance-etudiant · Skill Claude pour étudiants en droit et finance

Un *skill* (compétence) pour Claude qui aide un étudiant en licence de droit / finance à travailler sur **ses propres cours** :

1. **Enrichir** les notes du professeur **sans jamais les modifier** : Claude ajoute seulement des blocs balisés (articles de loi, jurisprudence, définitions, points à vérifier), et un script vérifie que le texte original est resté identique mot pour mot.
2. **Vérifier** l'exactitude des informations (articles, arrêts, dates, chiffres) sur des **sources officielles** : Légifrance, service-public.fr, vie-publique.fr, Conseil constitutionnel, Conseil d'État, Cour de cassation, BOFiP, AMF, Banque de France, ANC, INSEE, EUR-Lex…
3. Faire des **fiches de révision**.
4. Faire des **quiz** (QCM, vrai/faux, cas pratiques, exercices chiffrés) avec corrigé sourcé.

Dans tous les modes, **les termes techniques sont conservés tels quels** : s'ils sont expliqués, l'explication est ajoutée à côté, le terme n'est jamais remplacé.

> *English summary: a Claude skill for French law & finance students. It enriches lecture notes by adding official legal sources without changing a word of the professor's text (verified by a script), fact-checks claims against official French government databases, and builds revision sheets and quizzes while keeping technical vocabulary intact.*

---

## Installation

### Claude Code (terminal ou application de bureau)

```bash
git clone https://github.com/<votre-compte>/droit-finance-etudiant-skill.git
cp -r droit-finance-etudiant-skill/droit-finance-etudiant ~/.claude/skills/
```

Redémarrez Claude Code. Le skill se déclenche tout seul quand vous parlez de vos cours, de Légifrance, de fiches ou de quiz.

### Claude.ai (web / application)

Téléchargez le fichier `droit-finance-etudiant.skill` depuis la page *Releases* du dépôt (ou zippez le dossier `droit-finance-etudiant/`), puis ajoutez-le dans **Paramètres → Capacités → Skills**.

### Pour la recherche sur Légifrance

Le skill utilise la recherche web de Claude (limitée aux sites officiels) ou un connecteur juridique s'il y en a un. Sans accès internet, il le signale et marque chaque ajout comme **non vérifié**.

---

## Exemples de demandes

- « Complète mes notes de droit des contrats avec les articles et les arrêts, sans toucher à ce que le prof a écrit » + fichier joint
- « Vérifie ma fiche d'institutions, est-ce que tout est encore à jour ? »
- « Fais-moi une fiche de révision du chapitre sur la hiérarchie des normes »
- « Fais un QCM de 10 questions sur la responsabilité délictuelle, corrigé à la fin »
- « Interroge-moi une question à la fois sur la comptabilité générale, avec des écritures au journal »

Voir [`exemples/`](exemples/) : un cours original et sa version enrichie.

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
python3 droit-finance-etudiant/scripts/verifier_ajouts.py cours_original.md cours_enrichi.md
```

Réponse `OK` = texte du professeur intact. Sinon, le script affiche les lignes modifiées.

---

## Structure du dépôt

```
droit-finance-etudiant-skill/
├── README.md
├── LICENSE                      (MIT)
├── exemples/                    cours original + version enrichie
└── droit-finance-etudiant/      ← le skill (dossier à installer)
    ├── SKILL.md                 instructions principales (4 modes, 3 règles)
    ├── references/
    │   ├── sources-officielles.md   sites officiels, méthode de recherche, pièges
    │   ├── enrichissement.md        quoi ajouter, types de blocs, exemple
    │   ├── verification.md          méthode et barème ✅ ⚠️ ❌ ❓
    │   └── fiches-et-quiz.md        modèles de fiche et formats de quiz
    ├── scripts/
    │   └── verifier_ajouts.py       contrôle que le texte original est intact
    └── evals/                   cas de test (format `claude plugin eval`)
```

---

## Limites et bon usage

- **Ce n'est pas un conseil juridique.** Pour une situation réelle, consultez un professionnel.
- **Intégrité académique** : le skill n'écrit pas vos devoirs notés à votre place ; il explique la méthode, vérifie les sources et relit vos brouillons.
- **Vérifiez toujours** les ajouts importants vous-même sur Légifrance : Claude peut se tromper, d'où les liens et les dates de consultation.
- **Ne publiez pas les cours de vos professeurs** sur GitHub sans leur accord : ils sont protégés par le droit d'auteur. Le `.gitignore` exclut un dossier `mes-cours/` pour vous éviter de les envoyer par erreur.

## Licence

MIT, voir [LICENSE](LICENSE).
