# Lex Appeal : guide d'utilisation

*Lex* (la loi, en latin) et *appeal* (le charme, mais aussi l'appel). Un assistant Claude pour réviser le droit à partir de **vos propres cours**.

Guide de la version **V7.3**.

## Ce que fait Lex Appeal

Vous donnez vos notes, votre fiche ou votre copie. Lex Appeal ajoute des sources officielles sans rien changer à votre texte et vérifie ce qui est juste et à jour. Il fait aussi des fiches et des quiz, et corrige vos copies avec des conseils.

## Les 4 règles qu'il respecte toujours

1. Le texte du professeur n'est jamais modifié. Tout ce que Claude ajoute est dans un bloc ➕ ou ⚠️, et un petit script vérifie que l'original est intact, mot pour mot.
2. Les termes techniques restent tels quels : *nullité*, *résolution*, *capitaux propres*… Si un terme est expliqué, l'explication est ajoutée à côté.
3. Seules les sources vérifiées sont citées. Un article ou un arrêt n'est cité que s'il a été trouvé sur une source officielle (Légifrance via OpenLegi, Conseil constitutionnel, service-public…). Sinon : **❓ non vérifié**, avec un lien pour vérifier vous-même.
4. Vos documents restent privés. Cours, copies, annales et notes sont lus mais jamais publiés : rien ne part sur GitHub, dans une suggestion ou un commit. (L'utilisation de vos conversations pour entraîner les modèles se règle dans les paramètres de confidentialité de claude.ai.)

## Les commandes (Claude Code)

Tapez `/` dans Claude Code puis le nom de la commande. Glissez votre fichier dans la conversation ou indiquez son nom.

| Commande | Quand l'utiliser | Exemple |
|---|---|---|
| `/lex-aide` | Pour revoir ce guide en bref | `/lex-aide` |
| `/lex-enrichir` | Compléter vos notes avec articles, arrêts, définitions, sans toucher au texte du prof | `/lex-enrichir cours_contrats.md` |
| `/lex-verifier` | Savoir si une fiche ou des phrases sont justes et **à jour** | `/lex-verifier fiche_intro_droit.md` |
| `/lex-fiche` | Transformer un chapitre en fiche de révision (1 à 2 pages) | `/lex-fiche cours_institutions.md chapitre 3` |
| `/lex-quiz` | Vous entraîner : QCM, vrai/faux, cas pratique | `/lex-quiz responsabilité délictuelle 10 une par une` |
| `/lex-corriger` | Faire corriger une dissertation, un commentaire d'arrêt ou un cas pratique | `/lex-corriger ma_dissert.docx entraînement` |
| `/lex-retour` | Comprendre une copie **rendue** : les remarques du prof et la note | `/lex-retour ma_copie.pdf remarques.jpg 11/20` |
| `/lex-notions` | Réviser les termes, grands principes et grands concepts avec leurs définitions exactes | `/lex-notions cours_contrats.md flashcards` |
| `/lex-suggestion` | Envoyer une idée ou signaler un problème à l'auteur du skill | `/lex-suggestion ajouter un mode pour les TD` |

**Sans commande, ça marche aussi.** Écrivez simplement « vérifie ma fiche », « fais-moi un QCM sur la hiérarchie des normes », « corrige mon commentaire » : le skill se déclenche tout seul. Sur **claude.ai** et sur l'application mobile, les commandes existent si vous installez le plugin (voir le [README](README.md#installation)) : elles s'appellent alors `/lex:lex-fiche`, `/lex:lex-quiz`, etc.

## Ce que vous obtenez, mode par mode

### Enrichir
Vos notes, identiques, avec des blocs ajoutés après les paragraphes concernés :
- **➕ Article** : le texte exact de l'article (Légifrance) et son statut ;
- **➕ Jurisprudence** : l'arrêt, sa date, son apport en une phrase ;
- **➕ Définition** : un terme technique expliqué ;
- **⚠️ Point à vérifier** : une référence ancienne ou une erreur possible dans le cours (par ex. l'ancien art. 1134, devenu 1103 en 2016). Rien n'est corrigé dans le texte : c'est à vous d'en parler au professeur.

### Vérifier
Un tableau : votre phrase citée telle quelle → **✅ Confirmé · ⚠️ À nuancer · ❌ Inexact · ❓ Non vérifiable** → source officielle → commentaire.
Pour les articles, les lois et les arrêts, un numéro qui existe ne suffit pas : Claude compare le numéro, la date, l'objet et l'état, essaie les autres écritures (R. 442-1, R*442-1) et repère les numéros du Code civil réattribués en 2016. Une référence introuvable est marquée ❓, pas « inventée ». Il relit aussi ses ⚠️ et ❌ avant de répondre.

Claude fait d'abord toutes les recherches en une fois (requêtes groupées, un seul agent), compare chaque phrase avec les textes officiels, puis reprend chaque ⚠️ et ❌ avant de répondre.

### Fiche de révision
Le plan du prof, ses définitions mot pour mot, les articles et arrêts clés, les distinctions à ne pas confondre, les pièges classiques et un glossaire.

### Quiz
Les questions viennent d'abord et le corrigé après, avec chaque réponse justifiée et sourcée. En mode « une par une », Claude vous interroge, corrige et compte les points.

### Corriger ma copie
1. Claude corrige tout de suite, puis vous demande ce qui lui manque pour ajuster : le sujet, des **annales corrigées** ou un corrigé type, le **barème**, le **document de méthode** (guide de la fac), et s'il s'agit d'un entraînement ou d'une copie notée.
2. Il vous donne : ce qui marche, les erreurs classées de la plus coûteuse à la moins coûteuse (fond, méthode, vocabulaire, forme), 3 priorités pour la prochaine fois.
3. Il ne réécrit pas votre copie : au plus une phrase en exemple. Pour une copie notée, c'est vous qui corrigez.
4. Il peut tenir un fichier `mes-erreurs-recurrentes.md` pour suivre vos progrès d'une copie à l'autre.

**Sur quoi il se base pour corriger et faire les fiches**, dans cet ordre :
0. les vraies attentes de vos profs, tirées de vos copies notées (`mes-copies/`) et de vos annales (`mes-annales/`) : ce qu'ils valorisent, ce qu'ils sanctionnent, les bonnes pratiques des corrigés ;
1. le corrigé ou le barème de votre professeur, si vous le donnez ;
2. la méthode de votre fac (fichier `references/methode-fac.md` : fiche d'arrêt, dissertation, commentaire, cas pratique), c'est la grille principale ;
3. des annales corrigées trouvées en ligne, sur les sites de facs, avec le lien ;
4. la méthode universitaire générale.

Si le prof vous a rendu la copie : donnez la copie, les remarques (annotations, appréciation, rapport de correction, même en photo) et la note. Lex Appeal :
- explique chaque remarque telle qu'elle est écrite (« HS », « paraphrase », « pb ? »…) et la règle de méthode derrière ;
- explique d'où vient la note et les 3 changements qui auraient rapporté le plus ;
- ne conteste jamais la note : c'est la correction du prof qui fait foi ;
- tient un fichier `mes-notes.md` pour suivre vos progrès et caler ses estimations sur la façon de noter de chaque prof.

### Notions clés
Pour les termes techniques, les grands principes et les grands concepts, vous obtenez le terme original, la définition du cours mot pour mot, la définition officielle avec sa source, le fondement, et ce qu'il ne faut pas confondre. En option : un quiz, ou des cartes à importer dans Anki (terme au recto, définition et source au verso).

> Lex Appeal n'accède ni à Dalloz ni aux autres contenus payants : il n'utilise que les pages publiques qu'il peut ouvrir.

### Doctrine et commentaires
Demandez « tu as de la doctrine là-dessus ? ». Le skill cite la revue Titre VII, la RDLF, les commentaires des juridictions et les rapports sur les réformes, avec l'auteur et le lien, et ne les présente jamais comme la loi. Pour HAL et OpenEdition, il donne seulement le lien à lire.

## OpenLegi : la recherche dans Légifrance

Chacun crée son propre compte, une seule fois.

1. Créer un compte sur [openlegi.fr](https://www.openlegi.fr/accounts/signup/).
2. Brancher le connecteur
   - claude.ai : Paramètres → Connecteurs → Ajouter un connecteur personnalisé, avec l'adresse `https://mcp.openlegi.fr/legifrance/mcp`. Si un *Client ID* est demandé, copiez celui indiqué [sur cette page](https://www.openlegi.fr/documentation/demarrage-rapide/probleme-connexion-claude-oauth/), laissez le *Client Secret* vide, puis connectez-vous à OpenLegi.
   - Claude Code : copiez l'adresse du service depuis votre [tableau de bord](https://auth.openlegi.fr/users/dashboard/) (elle contient votre jeton personnel), puis lancez `claude mcp add --transport http openlegi "ADRESSE_COPIÉE"`.
3. Ne partagez jamais cette adresse avec jeton. En cas de fuite, régénérez le jeton depuis le tableau de bord.

### Version plus rapide : votre propre clé Légifrance (facultatif)

Sans clé, vous partagez la limite d'utilisation avec les autres comptes gratuits. Avec votre clé PISTE, gratuite, vos recherches ne sont plus décomptées (hors protection anti-abus).

La clé n'est pas obligatoire. Le skill groupe ses recherches pour en faire le moins possible. Si la limite est atteinte, il cherche sur d'autres sites officiels, attend quand l'attente est courte, et sinon vous indique les points « à reprendre » : écrivez « reprends » un peu plus tard.

1. Créez un compte sur [piste.gouv.fr](https://piste.gouv.fr), puis une application abonnée à l'**API Légifrance**. L'approbation peut prendre quelques jours.
2. Dans l'application, en environnement **Production** (pas Sandbox), copiez le **Client ID** et le **Consumer Secret** (pas les « API Keys »).
3. Sur OpenLegi : tableau de bord → **Clés OAuth** → **Ajouter une clé**, collez les deux valeurs, attendez le statut **Active**.

Détail : [documentation OpenLegi](https://www.openlegi.fr/documentation/demarrage-rapide/cles-api-personnelles/).

> Lors d'un essai en décembre 2026, les codes et la jurisprudence judiciaire et administrative répondaient avec un compte gratuit. Si OpenLegi demande un abonnement, le skill passe par les sites des juridictions.

## Conditions d'utilisation

- Lex Appeal **n'accède pas à Dalloz**, ni aux autres bases payantes avec votre compte.
- Ne partagez ni ne publiez de documents protégés.
- Vos jetons et clés restent privés.

## Installer

| Où | Comment |
|---|---|
| **Claude Code** (Mac / PC) | Copier le dossier `lex-appeal/` dans `~/.claude/skills/` et les fichiers de `commands/` dans `~/.claude/commands/` (créer ces deux dossiers s'ils n'existent pas) |
| **claude.ai** (web, appli, mobile) | Paramètres → Capacités → Skills → importer `lex-appeal.skill`, à télécharger sur la page [Releases](https://github.com/blackxmat/Lex-appeal/releases) (ou zipper le dossier `lex-appeal/`). Activer **Exécution de code** et **Recherche web** |

## Bon usage

- ✅ Pour réviser, comprendre et vérifier vos cours.
- ✅ Pour vous entraîner et progresser sur la méthode.
- ❌ Pas pour rendre un devoir écrit par Claude : c'est contraire à l'intégrité académique, et le skill ne le fera pas.
- ❌ Pas un conseil juridique pour une situation réelle : voyez un professionnel.
- ⚠️ Vérifiez toujours les références importantes avant un examen : Claude peut se tromper, et c'est pour ça qu'il donne les liens.
- 🔒 Ne publiez pas les cours de vos professeurs sans leur accord.
