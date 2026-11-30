#!/usr/bin/env python3
"""Check reference identifiers against Europe PMC. This is bibliographic QA, not peer review."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import json
import os
import re
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
FILES = sorted((ROOT / "src/content/mitai").glob("*.md"))
BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

def fetch_record(source):
    pmid, doi = source.get("pmid"), source.get("doi")
    query = f"EXT_ID:{pmid}" if pmid else f'DOI:"{doi}"'
    url = BASE + "?" + urlencode({"query": query, "format": "json", "resultType": "core", "pageSize": 5})
    req = Request(url, headers={"User-Agent": "SveikatosMitai-ReferenceCheck/1.0"})
    with urlopen(req, timeout=8) as response:
        payload = json.loads(response.read().decode("utf-8"))
    results = payload.get("resultList", {}).get("result", [])
    if pmid:
        results = [r for r in results if str(r.get("pmid", "")) == str(pmid)]
    elif doi:
        results = [r for r in results if (r.get("doi") or "").lower() == doi.lower()]
    return results[0] if results else None

def main():
    warnings, errors, tasks = [], [], []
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
            label = f"{path.name} · šaltinis {index}"
            if not source.get("pmid") and not source.get("doi"):
                if source.get("url"):
                    warnings.append(f"{label}: tik URL – reikalingas rankinis patikrinimas")
                else:
                    warnings.append(f"{label}: nėra PMID, DOI ar URL")
                continue
            tasks.append((label, source))

    checked = 0
    with ThreadPoolExecutor(max_workers=10) as pool:
        futures = {pool.submit(fetch_record, source): (label, source) for label, source in tasks}
        for future in as_completed(futures):
            label, source = futures[future]
            checked += 1
            try:
                record = future.result()
            except Exception as exc:
                warnings.append(f"{label}: Europe PMC užklausa nepavyko ({exc})")
                continue
            if not record:
                warnings.append(f"{label}: identifikatorius nerastas Europe PMC (PMID={source.get('pmid') or '-'}, DOI={source.get('doi') or '-'})")
                continue
            record_doi = (record.get("doi") or "").lower()
            record_pmid = str(record.get("pmid") or "")
            if source.get("pmid") and record_pmid != str(source["pmid"]):
                warnings.append(f"{label}: PMID nesutampa su grąžintu įrašu")
            if source.get("doi") and record_doi and record_doi != source["doi"].lower():
                warnings.append(f"{label}: DOI nesutampa su PMID įrašu ({record_doi})")
            title = re.sub(r"[^a-z0-9]", "", source.get("pavadinimas", "").lower())
            official = re.sub(r"[^a-z0-9]", "", (record.get("title") or "").lower())
            similarity = SequenceMatcher(None, title, official).ratio()
            if similarity < 0.62:
                warnings.append(f"{label}: pavadinimas skiriasi nuo bibliografinio įrašo (panašumas {similarity:.0%})")
            pub_types = [str(x).lower() for x in (record.get("pubTypeList", {}).get("pubType") or [])]
            if any("retracted publication" in x or "retraction of publication" in x for x in pub_types):
                warnings.append(f"{label}: publikacijos tipas rodo galimą ATŠAUKIMĄ – būtina redakcinė peržiūra")
            if not source.get("patikrinta", False):
                warnings.append(f"{label}: frontmatter patikrinta=false")

    lines = [
        "# Europe PMC bibliografinės patikros rezultatai",
        "",
        f"- Straipsnių: {len(FILES)}",
        f"- Patikrinta bibliografinių įrašų: {checked}",
        f"- Įspėjimų: {len(warnings)}",
        f"- Struktūrinių klaidų: {len(errors)}",
        "",
    ]
    lines.extend([f"- ⚠️ {item}" for item in sorted(warnings)])
    lines.extend([f"- ❌ {item}" for item in errors])
    lines.extend(["", "**Pastaba:** automatinė patikra nenustato įrodymų kokybės ir nepakeičia pilno teksto ar specialisto recenzijos."])
    report = "\n".join(lines) + "\n"
    print(report)
    Path(os.environ.get("GITHUB_STEP_SUMMARY", "/tmp/reference-check-summary.md")).write_text(report, encoding="utf-8")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
