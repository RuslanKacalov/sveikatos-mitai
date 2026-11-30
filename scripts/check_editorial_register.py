#!/usr/bin/env python3
"""Validate the public editorial status and correction registers."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ARTICLES_DIR = ROOT / "src/content/mitai"
REGISTRY_PATH = ROOT / "src/data/redakcijos-registras.json"
CORRECTIONS_PATH = ROOT / "src/data/pataisymai.json"
ALLOWED = {"redakciskai-patikslinta", "pilnas-auditas-laukia"}

def fail(message):
    print(f"ERROR: {message}")
    return 1

def main():
    try:
        registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        corrections = json.loads(CORRECTIONS_PATH.read_text(encoding="utf-8"))
    except Exception as exc:
        return fail(f"Nepavyko perskaityti JSON registro: {exc}")

    files = {p.stem for p in ARTICLES_DIR.glob("*.md")}
    entries = registry.get("articles", [])
    ids = [entry.get("id") for entry in entries]
    if len(ids) != len(set(ids)):
        return fail("Redakcijos registre yra pasikartojančių straipsnių ID.")
    if set(ids) != files:
        missing = sorted(files - set(ids))
        stale = sorted(set(ids) - files)
        return fail(f"Registro ID nesutampa su straipsniais. Trūksta: {missing}; neegzistuoja: {stale}")
    for entry in entries:
        if entry.get("audito_busena") not in ALLOWED:
            return fail(f"Neleistina audito būsena: {entry.get('id')}")

    correction_ids = set()
    for item in corrections:
        article_id = item.get("article_id")
        if article_id not in files:
            return fail(f"Pataisymų registre neegzistuojantis straipsnis: {article_id}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", item.get("date", "")):
            return fail(f"Neteisinga pataisymo data: {item}")
        if not item.get("title") or not item.get("summary"):
            return fail(f"Pataisymo įrašui trūksta pavadinimo arba santraukos: {item}")
        key = (item["date"], article_id, item["title"])
        if key in correction_ids:
            return fail(f"Dubliuojamas pataisymo įrašas: {key}")
        correction_ids.add(key)

    counts = {}
    for entry in entries:
        status = entry["audito_busena"]
        counts[status] = counts.get(status, 0) + 1
    print(f"Editorial register OK: {len(files)} articles; "
          f"{counts.get('redakciskai-patikslinta', 0)} editorially refined; "
          f"{counts.get('pilnas-auditas-laukia', 0)} full audits pending; "
          f"{len(corrections)} public corrections.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
