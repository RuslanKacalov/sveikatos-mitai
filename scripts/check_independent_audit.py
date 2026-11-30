#!/usr/bin/env python3
"""Validate that independent audit and expert review states are evidence-backed."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "src/data/nepriklausomo-audito-registras.json"
REVIEWS = ROOT / "src/data/recenziju-registras.json"
ARTICLES = {p.stem for p in (ROOT / "src/content/mitai").glob("*.md")}
CHECKS = {"full_text", "design", "population", "intervention", "outcomes", "bias", "retraction", "directness", "safety"}

def fail(message):
    print("ERROR: " + message)
    return 1

def main():
    try:
        audit = json.loads(AUDIT.read_text(encoding="utf-8"))
        reviews = json.loads(REVIEWS.read_text(encoding="utf-8"))
    except Exception as exc:
        return fail(f"JSON parse failed: {exc}")
    entries = audit.get("articles", [])
    ids = [x.get("article_id") for x in entries]
    if len(ids) != len(set(ids)) or set(ids) != ARTICLES:
        return fail("Independent audit register IDs do not exactly match the article collection.")
    for item in entries:
        if item.get("status") not in {"nepradetas", "vyksta", "baigtas"}:
            return fail(f"Invalid audit status for {item.get('article_id')}")
        checks = item.get("checks", {})
        if set(checks) != CHECKS or not all(isinstance(checks[k], bool) for k in CHECKS):
            return fail(f"Missing or invalid audit checklist for {item.get('article_id')}")
        if item["status"] == "baigtas":
            if not all(checks.values()) or not item.get("last_checked") or not item.get("reviewer"):
                return fail(f"Audit marked complete without all checks and responsible reviewer: {item.get('article_id')}")
    for review in reviews.get("reviews", []):
        required = ["article_id", "review_date", "qualification", "scope", "conclusion", "reviewer_display", "consent_to_publish"]
        if any(not review.get(k) for k in required):
            return fail(f"Public review record missing required data: {review}")
        if review["article_id"] not in ARTICLES:
            return fail(f"Review points to unknown article: {review['article_id']}")
        if review.get("consent_to_publish") is not True:
            return fail("A public reviewer entry must have explicit publication consent.")
    print(f"Independent audit register OK: {len(entries)} articles; "
          f"{sum(x['status'] == 'baigtas' for x in entries)} completed; "
          f"{len(reviews.get('reviews', []))} public expert reviews.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
