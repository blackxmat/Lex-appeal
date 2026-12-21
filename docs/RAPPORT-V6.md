<div align="center">

# ⚖️ Lex Appeal · V6 et V6-01

**OpenLegi pour Légifrance · Dalloz retiré · Conditions d'utilisation**

Décembre 2026

[PR 12 · V6](https://github.com/blackxmat/Lex-appeal/pull/12) · PR 13 · V6-01

</div>

---

## En bref

| Version | Pull request | Contenu |
|---|---|---|
| **V6** | [#12](https://github.com/blackxmat/Lex-appeal/pull/12) | Nouvelle source juridique, nouvelles règles d'accès, sécurité mise à jour |
| **V6-01** | #13 | Ce rapport de version, sans changement du skill |

---

## 🔎 V6 : ce qui change

### OpenLegi remplace Legal Data Hunter

| | Avant | Avec la V6 |
|---|---|---|
| Connecteur juridique | Legal Data Hunter | **OpenLegi**, le seul connecteur MCP juridique utilisé |
| Sans connecteur | Sites officiels | Sites officiels (inchangé) |
| Compte | — | Chacun crée le sien |
| Clé Légifrance (PISTE) | — | Facultative, pour ne plus partager la limite d'utilisation |

Les étapes d'installation sont dans le `GUIDE.md`.

### Plus d'accès à Dalloz

Le skill ne consulte pas Dalloz, ni en ligne, ni par une bibliothèque ou un navigateur. Il n'ouvre pas non plus d'autre base payante avec le compte de l'étudiant.

### Conditions d'utilisation

Ajoutées au `README.md` et au `GUIDE.md` :

- pas d'accès à Dalloz ;
- pas de rediffusion de documents protégés ;
- les jetons et les clés restent privés.

### 🔒 Sécurité

- Les recherches ne contiennent que la référence juridique, jamais un passage d'un cours ou d'une copie.
- Aucun jeton, clé ou mot de passe n'est écrit dans les fichiers. S'il en reçoit un, le skill conseille de le régénérer.
- `SECURITY.md` couvre désormais les jetons OpenLegi, les clés PISTE et les identifiants de bibliothèque.

### ✅ Vérification des références

Un numéro d'article qui existe ne suffit pas : le skill compare le numéro, la date, l'objet et l'état avec le texte officiel.

---

## 🧪 Ce qui a été testé

| Contrôle | Résultat |
|---|---|
| Liens et fichiers référencés | ✅ Aucun lien cassé ajouté |
| Fichiers privés et clés dans la PR 12 | ✅ Aucun |
| Analyse CodeQL de la PR 12 | ✅ Réussie |
| OpenLegi avec un compte gratuit | ✅ Codes et jurisprudence judiciaire et administrative accessibles, 10 résultats par page au maximum |

**Pas encore testé**

- Les cas de test (`evals/`) n'ont pas été relancés sur la V6.
- Le fonctionnement avec une clé PISTE personnelle.
- Les étapes d'installation d'OpenLegi, reprises de leur documentation.
- La V6 sur un cours complet.

---

## ⬆️ Mettre à jour

Après la fusion de la PR 12 :

```bash
git pull
cp -r lex-appeal ~/.claude/skills/
cp commands/*.md ~/.claude/commands/
```

Sur claude.ai, réimportez le skill, puis ajoutez le connecteur OpenLegi.
