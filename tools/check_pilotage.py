#!/usr/bin/env python3
"""Gate documentaire et périmètre Android ; aucun effet de bord."""
import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="3d569b93ed1a7795f320d02a6058a9f897c85c7c")
    args = parser.parse_args()
    errors = []
    for name in ("AGENTS.md", "GOALS.md", "PLANS.md", "STATUS.md", "ACCEPTANCE.md", "DECISIONS.md"):
        if not (ROOT / name).is_file() or not (ROOT / name).read_text().strip():
            errors.append("Référentiel absent : " + name)
    entry = (ROOT / "AGENTS.md").read_text() if (ROOT / "AGENTS.md").is_file() else ""
    if len([line for line in entry.splitlines() if line.strip()]) > 15:
        errors.append("AGENTS.md doit rester un point d'entrée court.")
    for name in ("GOALS.md", "PLANS.md", "STATUS.md", "ACCEPTANCE.md", "DECISIONS.md", "tools/check_pilotage.py"):
        if name not in entry:
            errors.append("Référence manquante dans AGENTS.md : " + name)
    for name, heading in (("PLANS.md", "Protocole permanent transféré"), ("DECISIONS.md", "Acquis historiques transférés")):
        if not (ROOT / name).is_file() or heading not in (ROOT / name).read_text():
            errors.append("Section de référence absente : " + name)
    status = (ROOT / "STATUS.md").read_text() if (ROOT / "STATUS.md").is_file() else ""
    rows = re.findall(r"^\| (0[1-7]) \| (À FAIRE|EN COURS|RÉALISÉ|VALIDÉ|ÉCHOUÉ|BLOQUÉ) \| (.+?) \|$", status, re.M)
    if [r[0] for r in rows] != [f"{i:02}" for i in range(1, 8)]:
        errors.append("Les sept étapes doivent figurer une seule fois dans STATUS.md.")
    active = re.search(r"Étape active : (0[1-7])\.", status)
    if not active:
        errors.append("Étape active absente.")
    elif rows and any(s == "EN COURS" and i != active.group(1) for i,s,p in rows):
        errors.append("Étape concurrente.")
    for i, state, proof in rows:
        if state == "VALIDÉ" and not re.search(r"https://|[0-9a-f]{40}|SHA-256", proof):
            errors.append("Validation sans référence de preuve : " + i)
    try:
        changed = git("diff", "--name-only", args.base, "HEAD").splitlines()
        changed += git("diff", "--name-only", "HEAD").splitlines()
        changed += git("ls-files", "--others", "--exclude-standard").splitlines()
        for p in set(changed):
            if p.startswith("android/") or (p.startswith(".github/workflows/") and "android" in p.lower()):
                errors.append("Périmètre Android modifié : " + p)
    except subprocess.CalledProcessError:
        errors.append("Référence Git non accessible.")
    if errors:
        print("\n".join(sorted(set(errors))), file=sys.stderr)
        return 1
    print("Contrôles documentaires et périmètre Android : OK (pas une recette fonctionnelle).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
