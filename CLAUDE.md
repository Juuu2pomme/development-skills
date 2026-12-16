# development-skills

Fork adapté de mattpocock/skills, deux plugins : `plugins/dev` (commandes) et `plugins/element-dev` (briques, `user-invocable: false`).

- Toute référence à un autre skill utilise le nom complet (`dev:review`, `element-dev:tdd`). `scripts/check_skills.py` le vérifie, lancé par la CI.
- Pour écrire ou modifier un skill, appeler le skill `element-dev:writing-for-agents`.
- Toute adaptation par rapport à l'upstream est notée dans `UPSTREAM.md`.
- Une modification = une branche + une PR, jamais de push direct sur `main`.
