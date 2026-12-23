# Lex Appeal : versions V7 à V7.2

Décembre 2026 · version actuelle : **V7.2**

La série V7 rend le skill utilisable sans clé Légifrance personnelle, confie la recherche à un seul agent et ajoute l'export Anki.

## En bref

| Version | Contenu |
|---|---|
| **V7** | Sous-agents et tests sur Sonnet 5.6 |
| **V7.01** | Requêtes OpenLegi groupées, repli sur les sites officiels ([PR 21](https://github.com/blackxmat/Lex-appeal/pull/21), [PR 22](https://github.com/blackxmat/Lex-appeal/pull/22)) |
| **V7.1** | Un seul agent cherche, liste d'appels préparée par script, export Anki |
| **V7.2** | Deux corrections : correction de copie et détection d'OpenLegi ([PR 24](https://github.com/blackxmat/Lex-appeal/pull/24)) |

## Ce qui change

### Recherche et vérification

- Un seul agent fait la recherche : toute la liste en entrée, requêtes OpenLegi groupées (une par code, 10 articles au plus, une pour les pourvois), envoyées l'une après l'autre. Les vérificateurs en parallèle sont supprimés.
- Le skill compare ensuite chaque affirmation au texte officiel, puis reprend chaque ⚠️ et ❌.
- `scripts/reperer_references.py --requetes` écrit la liste des appels.

### Sans clé personnelle

Quand la limite d'accès partagé est atteinte, le skill passe par les sites officiels, attend si l'attente est courte, et sinon marque les points « à reprendre ». Il ne présente pas la clé comme la solution.

### Export Anki

Les notions clés peuvent être exportées dans un fichier à importer dans Anki ([issue 23](https://github.com/blackxmat/Lex-appeal/issues/23)).

### Corrections (V7.2)

- La correction d'une copie demande toujours le corrigé, le barème ou la méthode qui manque, et donne le numéro actuel d'un ancien article.
- Le skill et `/lex-aide` cherchent les outils OpenLegi, y compris les outils différés, avant de les dire absents.

## Ce qui a été testé

| Contrôle | Résultat |
|---|---|
| Tests automatiques des scripts (V7.2) | ✅ Réussis |
| Essai réel sur une fiche de 24 phrases (V7.1) | ✅ Tableau complet avec un seul agent ; OpenLegi refusait alors (limite atteinte), sources web officielles utilisées |

**Pas encore testé**

- La recherche groupée de la V7.1 avec OpenLegi qui répond.
- La reprise après une attente.
- Les corrections de la V7.2 avec le modèle.

## Mettre à jour

```bash
git pull
cp -r lex-appeal/* ~/.claude/skills/lex-appeal/
cp commands/*.md ~/.claude/commands/
```

Sur claude.ai, remplacez le skill par le `lex-appeal.skill` de la page [Releases](https://github.com/blackxmat/Lex-appeal/releases).
