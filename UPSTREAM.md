# Upstream

Base : [mattpocock/skills](https://github.com/mattpocock/skills) **1.3.2** (licence MIT, voir `LICENSE`).
Le premier commit du dépôt est la copie brute de l'upstream : `git diff <premier commit>..main` montre toutes nos adaptations.

## Correspondance des noms

| Upstream | Ici |
|---|---|
| setup-matt-pocock-skills | `dev:setup` |
| grill-with-docs | `dev:interview-with-doc` |
| grill-me | `dev:interview` |
| prototype | `dev:prototype` |
| handoff | `dev:handoff` |
| to-spec | `dev:spec` |
| to-tickets | `dev:tickets` |
| implement | `dev:code` |
| implement-spec | `dev:code-all` |
| code-review | `dev:review` |
| retro | `dev:retro` |
| diagnosing-bugs | `dev:diag-bug` |
| wayfinder | `dev:explore` |
| to-questionnaire | `dev:questionnaire` |
| improve-codebase-architecture | `dev:improve-codebase-arch` |
| grilling, domain-modeling, tdd, pr, codebase-design, research, writing-for-agents | `element-dev:<même nom>` |

**Non repris :** triage, wizard, wait-what, teach, ask-matt, et les dossiers `in-progress`, `misc`, `deprecated`.

## Adaptations

- Noms et références croisées réécrits (`dev:` / `element-dev:`). Briques masquées du menu `/` (`user-invocable: false`).
- `dev:setup` écrit toujours `docs/agents/labels.md` (deux étiquettes : `ready-for-agent`, `ready-for-human`) et une règle `### Language` dans le `CLAUDE.md` du projet.
- Langue : spec, tickets, ADR, définitions du glossaire, rapports en français par défaut (`dev:setup` propose d'en changer) ; code, commits et termes du glossaire en anglais.
- `dev:tickets` marque `ready-for-human` tout ticket que l'agent ne doit pas faire seul (mise en ligne, clés, compte, service payant) ou qu'une personne doit vérifier.
- Sections « PR/MR comme surface de triage » retirées des modèles de suivi.
- Fichiers `agents/openai.yaml` (Codex) non repris.
