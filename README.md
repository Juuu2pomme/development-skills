# development-skills

Les skills de développement que nous utilisons tous les jours chez [Node Studio](https://nodestudio.io) avec Claude Code.

Elles sont petites, indépendantes et faciles à adapter. Prenez celles qui vous servent, modifiez-les, construisez votre propre façon de travailler avec.

Adaptées de [mattpocock/skills](https://github.com/mattpocock/skills) (licence MIT). Les différences avec l'original sont dans [UPSTREAM.md](UPSTREAM.md).

## Installation

Le plus simple : donnez le lien de ce dépôt à Claude Code et demandez-lui de l'installer.

### 1. Récupérer les skills

```bash
claude plugin marketplace add Juuu2pomme/development-skills
claude plugin install dev@development-skills
claude plugin install element-dev@development-skills
```

Ouvrez une nouvelle session Claude Code : les commandes apparaissent quand vous tapez `/dev:`.

- **`dev`** : les commandes que vous lancez.
- **`element-dev`** : les briques que ces commandes utilisent. Elles n'apparaissent pas dans le menu `/`.

Pour mettre à jour : `claude plugin marketplace update development-skills`, puis une nouvelle session.

### 2. Lancer `/dev:setup`

Une fois par dépôt. Il vous demande :

- où vivent vos tickets (GitHub, GitLab, des fichiers dans le dépôt, ou autre chose que vous décrivez) ;
- quelles étiquettes mettre sur les tickets ;
- dans quelle langue écrire les documents que vous lisez (français par défaut).

### 3. C'est prêt.

## Les commandes

| Commande | Ce qu'elle fait |
|---|---|
| `/dev:interview` | Claude vous pose des questions une par une jusqu'à ce que le besoin soit clair. Pour réfléchir à n'importe quel sujet. |
| `/dev:interview-with-doc` | La même interview sur un projet de code. En plus, elle note les mots du projet (`GLOSSARY.md`) et les décisions (`docs/adr/`). |
| `/dev:explore` | Pour un chantier trop gros pour une seule conversation : une carte des décisions à prendre, une par session. |
| `/dev:prototype` | Un prototype jetable quand il faut voir pour décider : variantes d'écran, ou règle métier jouable en HTML. |
| `/dev:spec` | Transforme la conversation en spec, publiée comme un ticket. |
| `/dev:tickets` | Découpe une spec en petits tickets, chacun avec ce qui le bloque. |
| `/dev:code` | Code un ticket : les tests d'abord, puis le code, puis une relecture. |
| `/dev:code-all` | Code tous les tickets d'une spec en parallèle. |
| `/dev:review` | Relit les changements : règles du dépôt et conformité à la spec. |
| `/dev:diag-bug` | Une boucle de diagnostic pour un bug difficile. |
| `/dev:retro` | En fin de chantier : ce qu'il faudrait vérifier automatiquement la prochaine fois. |
| `/dev:handoff` | Résume la conversation pour la continuer dans une autre session. |
| `/dev:questionnaire` | Un questionnaire écrit quand les réponses sont chez quelqu'un d'autre. |
| `/dev:improve-codebase-arch` | Des pistes pour rendre le code plus simple à tester et à faire évoluer. |

Les briques (`element-dev:`) : `grilling` (la mécanique d'interview), `domain-modeling` (glossaire et décisions), `tdd` (tests d'abord), `pr` (texte de la pull request), `codebase-design` (vocabulaire d'architecture), `research` (recherche de sources), `writing-for-agents` (écrire une skill ou un `CLAUDE.md`).

## Licence

MIT. Skills d'origine : Matt Pocock. Adaptations : Node Studio.
