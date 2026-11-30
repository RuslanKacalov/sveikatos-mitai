#!/usr/bin/env python3
"""Batch-check PMID/DOI metadata. Bibliographic QA only; not peer review."""
from pathlib import Path
from difflib import SequenceMatcher
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen
import json
import os
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
FILES = sorted((ROOT / "src/content/mitai").glob("*.md"))
PUBMED = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
CROSSREF = "https://api.crossref.org/works/"

def get_json(url):
    req = Request(url, headers={"User-Agent": "SveikatosMitai-ReferenceCheck/1.0 (bibliographic QA)"})
    with urlopen(req, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))

def normalize(value):
    return re.sub(r"[^a-z0-9]", "", (value or "").lower())

def main():
    warnings, errors, sources = [], [], []
    for path in FILES:
        raw = path.read_text(encoding="utf-8")
        match = re.match(r"^---\s*\n(.*?)\n---(?:\s*\n|$)", raw, re.S)
        if not match:
            errors.append(f"{path.name}: nerasta YAML frontmatter pradžia/pabaiga")
            continue
        try:
            data = yaml.safe_load(match.group(1)) or {}
        except yaml.YAMLError as exc:
            errors.append(f"{path.name}: netaisyklingas YAML: {exc}")
            continue
        for index, source in enumerate(data.get("saltiniai", []), start=1):
            sources.append((f"{path.name} · šaltinis {index}", source))

    pmids = sorted({str(source["pmid"]) for _, source in sources if source.get("pmid")})
    pubmed_records = {}
    if pmids:
        try:
            query = urlencode({"db": "pubmed", "id": ",".join(pmids), "retmode": "json"})
            payload = get_json(PUBMED + "?" + query)
            result = payload.get("result", {})
            pubmed_records = {str(uid): result.get(str(uid), {}) for uid in result.get("uids", [])}
        except Exception as exc:
            warnings.append(f"PubMed masinė PMID užklausa nepavyko: {exc}")

    checked = 0
    for label, source in sources:
        pmid, doi = source.get("pmid"), source.get("doi")
        if not pmid and not doi:
            warnings.append(f"{label}: tik URL arba nėra identifikatoriaus – reikalingas rankinis patikrinimas")
            continue
        checked += 1
        record = None
        if pmid:
            record = pubmed_records.get(str(pmid))
            if not record:
                warnings.append(f"{label}: PMID {pmid} nerastas PubMed masinėje užklausoje")
                continue
            article_ids = record.get("articleids", []) or []
            record_doi = next((x.get("value", "").lower() for x in article_ids if x.get("idtype") == "doi"), "")
            if doi and record_doi and record_doi != doi.lower():
                warnings.append(f"{label}: DOI neatitinka PMID įrašo (PubMed DOI: {record_doi})")
            official_title = record.get("title", "")
            pub_types = [str(x).lower() for x in (record.get("pubtype") or [])]
        else:
            try:
                payload = get_json(CROSSREF + quote(doi, safe=""))
                record = payload.get("message", {})
            except Exception as exc:
                warnings.append(f"{label}: Crossref DOI užklausa nepavyko ({exc})")
                continue
            if (record.get("DOI") or "").lower() != doi.lower():
                warnings.append(f"{label}: Crossref grąžino nesutampantį DOI")
            official_title = (record.get("title") or [""])[0]
            pub_types = []
            relations = json.dumps(record.get("relation", {})).lower()
            if "is-retraction-of" in relations or "is-retracted-by" in relations:
                warnings.append(f"{label}: Crossref ryšys rodo galimą atšaukimą / atšaukiantį pranešimą")

        title = normalize(source.get("pavadinimas", ""))
        official = normalize(official_title)
        similarity = SequenceMatcher(None, title, official).ratio()
        if similarity < 0.62:
            warnings.append(f"{label}: pavadinimas skiriasi nuo oficialaus bibliografinio įrašo (panašumas {similarity:.0%})")
        if any("retracted publication" in x or "retraction of publication" in x for x in pub_types):
            warnings.append(f"{label}: publikacijos tipas rodo galimą ATŠAUKIMĄ – būtina redakcinė peržiūra")
        if not source.get("patikrinta", False):
            warnings.append(f"{label}: frontmatter patikrinta=false")

    lines = [
        "# Bibliografinių identifikatorių patikros rezultatai",
        "",
        f"- Straipsnių: {len(FILES)}",
        f"- Patikrinta bibliografinių įrašų: {checked}",
        f"- Naudota PubMed PMID: {len(pmids)}",
        f"- Įspėjimų: {len(warnings)}",
        f"- Struktūrinių klaidų: {len(errors)}",
        "",
    ]
    lines.extend([f"- ⚠️ {item}" for item in sorted(warnings)])
    lines.extend([f"- ❌ {item}" for item in errors])
    lines.extend(["", "**Pastaba:** automatinė patikra tikrina bibliografinius identifikatorius ir dalį metaduomenų. Ji nenustato įrodymų kokybės ir nepakeičia pilno teksto ar specialisto recenzijos."])
    report = "\n".join(lines) + "\n"
    print(report)
    Path(os.environ.get("GITHUB_STEP_SUMMARY", "/tmp/reference-check-summary.md")).write_text(report, encoding="utf-8")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
