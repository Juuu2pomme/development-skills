#!/usr/bin/env python3
"""Vérifie la cohérence des deux plugins : noms, références croisées, briques masquées, restes de l'upstream."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGINS = ("dev", "element-dev")
# Mentions de l'upstream autorisées (fichier relatif -> motif)
ALLOWED_UPSTREAM = {"plugins/dev/skills/setup/issue-tracker-github.md": "mattpocock/skills"}
FORBIDDEN = [r"setup-matt-pocock-skills", r"\btriage\b", r"ask-matt", r"\bwizard\b", r"wait-what", r"mattpocock"]

errors = []
skills = {}
for plugin in PLUGINS:
    for skill_md in sorted((ROOT / "plugins" / plugin / "skills").glob("*/SKILL.md")):
        folder = skill_md.parent.name
        text = skill_md.read_text()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"{skill_md}: frontmatter absent")
            continue
        front = m.group(1)
        name = re.search(r"^name:\s*(\S+)", front, re.M)
        if not name or name.group(1) != folder:
            errors.append(f"{skill_md}: name ({name.group(1) if name else 'absent'}) différent du dossier ({folder})")
        if not re.search(r"^description:", front, re.M):
            errors.append(f"{skill_md}: description absente")
        if plugin == "element-dev" and not re.search(r"^user-invocable:\s*false", front, re.M):
            errors.append(f"{skill_md}: une brique doit porter user-invocable: false")
        skills[f"{plugin}:{folder}"] = skill_md

refs = 0
for md in sorted((ROOT / "plugins").rglob("*.md")):
    rel = md.relative_to(ROOT).as_posix()
    text = md.read_text()
    for ref in re.findall(r"(?<![\w:-])((?:element-dev|dev):[a-z][a-z-]*)", text):
        refs += 1
        if ref not in skills:
            errors.append(f"{rel}: référence inconnue {ref}")
    for pattern in FORBIDDEN:
        for hit in re.finditer(pattern, text):
            line = text.count("\n", 0, hit.start()) + 1
            if ALLOWED_UPSTREAM.get(rel) and ALLOWED_UPSTREAM[rel] in text.splitlines()[line - 1]:
                continue
            errors.append(f"{rel}:{line}: reste de l'upstream « {hit.group(0)} »")

print(f"[INFO] {len(skills)} skills, {refs} références croisées vérifiées")
for e in errors:
    print(f"[ERROR] {e}")
sys.exit(1 if errors else 0)
