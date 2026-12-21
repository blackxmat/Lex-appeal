# Politique de sécurité

Lex Appeal est un skill Claude pour étudiants en droit et en finance. Il ne contient pas de serveur ni de base de données, mais il manipule des documents privés (cours, copies, annales) et lit des sites web. Cette page explique ce qui compte comme un problème de sécurité et comment le signaler sans l'exposer publiquement.

_Dernière mise à jour : 21 décembre 2026._

> **English summary:** please report vulnerabilities privately through GitHub's *Report a vulnerability* button (Security tab → Advisories). Do not open a public issue. Only the latest version on `main` is supported.

## Versions prises en charge

| Version | Prise en charge |
| --- | --- |
| `main` (dernière version) | ✅ Correctifs de sécurité |
| V4 (`Lex-appeal-V4`) | ✅ Tant que `main` n'a pas de version publiée plus récente |
| V3 et versions antérieures (`Lex-appeal-V3`, `Lex-appeal`) | ❌ Non prises en charge : mettez à jour vers `main` |

Les correctifs sont publiés sur `main`. Il n'y a pas de rétroportage sur les anciennes versions.

## Signaler une vulnérabilité

**N'ouvrez pas d'issue publique** et n'utilisez pas `/lex-suggestion` pour un problème de sécurité : les issues sont visibles par tout le monde.

Utilisez le signalement privé de GitHub :

1. Allez dans l'onglet **Security** du dépôt, puis **Advisories**.
2. Cliquez sur **Report a vulnerability** (ou ouvrez directement <https://github.com/blackxmat/Lex-appeal/security/advisories/new>).
3. Décrivez le problème : ce qui se passe, les étapes pour le reproduire, la version ou le commit concerné, et l'impact possible.

Il faut un compte GitHub. Le rapport n'est visible que par vous et par le mainteneur.

**Ne joignez jamais de vrai document personnel** (cours, copie, annale, note, `methode-fac.md`), même pour illustrer le problème. Si un exemple est nécessaire, inventez-en un ou décrivez-le en une phrase. Si une fuite concerne un document réel, indiquez seulement son emplacement (fichier, commit, lien) sans recopier son contenu.

## Ce qui entre dans le périmètre

Sont considérés comme des problèmes de sécurité :

- **Fuite de documents privés.** Un fichier exclu par le `.gitignore` (`mes-cours/`, `mes-copies/`, `mes-annales/`, `exemples/`, `mes-notes.md`, `mes-erreurs-recurrentes.md`, `mes-attentes-prof.md`, `lex-appeal/references/methode-fac.md`) qui se retrouve dans le dépôt, un commit, une branche, une PR, une release ou un tag. Cela vaut aussi pour un extrait de ces documents recopié dans un fichier public.
- **Le skill recopie du contenu privé là où il ne devrait pas**, par exemple dans une suggestion `/lex-suggestion`, un lien d'issue prérempli, un message de commit ou un fichier destiné à GitHub, en contradiction avec sa règle de confidentialité.
- **Injection de consignes (prompt injection) par une source.** Une page web, un PDF ou un document lu par le skill (y compris une source présentée comme officielle) qui contient des instructions cachées et parvient à faire agir Claude contre l'utilisateur : modifier le texte du professeur, envoyer des données, ouvrir un lien, publier quelque chose, ou faire passer une source non officielle pour Légifrance.
- **Contournement des garde-fous du skill**, par exemple un enchaînement de commandes qui modifie les notes du professeur sans les blocs `<!-- ajout:debut -->` / `<!-- ajout:fin -->` sans que `scripts/verifier_ajouts.py` le détecte.
- **Le skill envoie du contenu privé à un service extérieur**, par exemple un passage de cours ou de copie recopié dans une recherche web, une requête OpenLegi ou la consigne d'un sous-agent qui l'enverrait ailleurs. Les recherches ne doivent contenir que la référence juridique.
- **Le flux `/lex-suggestion`** : un lien prérempli qui pourrait embarquer des données personnelles, pointer vers un autre dépôt ou un autre site, ou être détourné pour publier automatiquement sans relecture de l'utilisateur.
- **Les scripts du dépôt** (`lex-appeal/scripts/`) : exécution de code inattendue, lecture ou écriture de fichiers hors de ce qui est demandé.
- **Secrets publiés par erreur** : jeton OpenLegi, clé d'API PISTE, identifiant de bibliothèque présent dans le dépôt ou son historique.

## Hors périmètre

Ces sujets ne relèvent pas de cette politique. Utilisez plutôt `/lex-suggestion` ou une issue normale :

- Une erreur juridique ou une source mal citée (c'est un bug de contenu, pas de sécurité).
- Le fonctionnement de Claude, de claude.ai ou de Claude Code eux-mêmes : signalez-le à Anthropic. Le réglage d'utilisation des conversations pour l'entraînement se fait dans les paramètres de confidentialité de claude.ai, pas dans le skill.
- Les failles de Légifrance ou d'autres sites officiels : signalez-les à leur éditeur.
- Les documents que vous partagez vous-même volontairement en dehors du skill.

## Délais de réponse

Ce projet est maintenu par une seule personne, sur son temps libre. Les délais sont donc indicatifs :

- **Accusé de réception** : sous 7 jours.
- **Premier diagnostic** (problème confirmé ou non, gravité) : sous 14 jours.
- **Correctif** : dès que possible, en priorité pour toute fuite de documents privés. Une fuite avérée est traitée en premier (retrait du fichier, nettoyage de l'historique si nécessaire, demande de purge du cache à GitHub).

Vous serez tenu informé dans l'advisory GitHub. Une fois le correctif publié, l'advisory peut être rendu public, avec votre accord pour être crédité.

## Divulgation responsable

Merci de laisser le temps de corriger avant d'en parler publiquement, et de ne pas exploiter le problème au-delà de ce qui est nécessaire pour le démontrer. En particulier, ne téléchargez pas et ne republiez pas de documents privés que vous auriez trouvés.
