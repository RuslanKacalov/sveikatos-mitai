#!/usr/bin/env python3
"""Check that article references resolve in Europe PMC. This is bibliographic QA, not peer review."""
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from difflib import SequenceMatcher
import json
import re
import sys
import time
import yaml

ROOT = Path(__file__).resolve().parents[1]
FILES = sorted((ROOT / "src/content/mitai").glob("*.md"))
BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

def fetch_record(pmid=None, doi=None):
    query = f"EXT_ID:{pmid}" if pmid else f'DOI:"{doi}"'
    url = BASE + "?" + urlencode({"query": query, "format": "json", "resultType": "core", "pageSize": 5})
    req = Request(url, headers={"User-Agent": "SveikatosMitai-ReferenceCheck/1.0"})
    with urlopen(req, timeout=25) as response:
        payload = json.loads(response.read().decode("utf-8"))
    results = payload.get("resultList", {}).get("result", [])
    if pmid:
        results = [r for r in results if str(r.get("pmid", "")) == str(pmid)]
    elif doi:
        results = [r for r in results if (r.get("doi") or "").lower() == doi.lower()]
    return results[0] if results else None

def main():
    warnings = []
    errors = []
    checked = 0
    print("# Europe PMC bibliografinių identifikatorių patikra")
    print()
    print("Automatinis bibliografinis patikrinimas nėra pilno teksto, metodologijos ar gydytojo recenzija.")
    print()
    for path in FILES:
        raw = path.read_text(encoding="utf-8")
        match = re.match(r"^---\\s*\\n(.*?)\\n---(?:\\s*\\n|$)", raw, re.S)
        if not match:
            errors.append(f"{path.name}: nerasta YAML frontmatter pradžia/pabaiga")
            continue
        try:
            data = yaml.safe_load(match.group(1)) or {}
        except yaml.YAMLError as exc:
            errors.append(f"{path.name}: netaisyklingas YAML: {exc}")
            continue
        for index, source in enumerate(data.get("saltiniai", []), start=1):
            checked += 1
            label = f"{path.name} · šaltinis {index}"
            pmid, doi = source.get("pmid"), source.get("doi")
            if not pmid and not doi and not source.get("url"):
                warnings.append(f"{label}: nėra PMID, DOI ar URL")
                continue
            if not pmid and not doi:
                warnings.append(f"{label}: tik URL – reikalingas rankinis patikrinimas")
                continue
            try:
                record = fetch_record(pmid=pmid, doi=doi)
                time.sleep(0.12)
            except Exception as exc:
                warnings.append(f"{label}: Europe PMC užklausa nepavyko ({exc})")
                continue
            if not record:
                warnings.append(f"{label}: identifikatorius nerastas Europe PMC (PMID={pmid or '-'}, DOI={doi or '-'})")
                continue
            record_doi = (record.get("doi") or "").lower()
            record_pmid = str(record.get("pmid") or "")
            if pmid and record_pmid != str(pmid):
                warnings.append(f"{label}: PMID nesutampa su grąžintu įrašu")
            if doi and record_doi and record_doi != doi.lower():
                warnings.append(f"{label}: DOI nesutampa su PMID įrašu ({record_doi})")
            title = source.get("pavadinimas", "")
            official_title = record.get("title", "")
            similarity = SequenceMatcher(None, re.sub(r"[^a-z0-9]", "", title.lower()), re.sub(r"[^a-z0-9]", "", official_title.lower())).ratio()
            if similarity < 0.62:
                warnings.append(f"{label}: pavadinimas skiriasi nuo bibliografinio įrašo (panašumas {similarity:.0%})")
            pub_types = [str(x).lower() for x in (record.get("pubTypeList", {}).get("pubType") or [])]
            if any("retracted publication" in x or "retraction of publication" in x for x in pub_types):
                warnings.append(f"{label}: publikacijos tipas rodo galimą ATŠAUKIMĄ – būtina redakcinė peržiūra")
            if not source.get("patikrinta", False):
                warnings.append(f"{label}: frontmatter patikrinta=false")
    print(f"- Rasta straipsnių: {len(FILES)}")
    print(f"- Patikrinta bibliografinių įrašų: {checked}")
    print(f"- Įspėjimų: {len(warnings)}")
    print(f"- Struktūrinių klaidų: {len(errors)}")
    print()
    for item in warnings:
        print(f"- ⚠️ {item}")
    for item in errors:
        print(f"- ❌ {item}")
    if warnings or errors:
        summary = Path(__import__("os").environ.get("GITHUB_STEP_SUMMARY", "/tmp/reference-check-summary.md"))
        summary.write_text(
            "# Europe PMC bibliografinės patikros rezultatai\\n\\n" +
            f"Straipsnių: {len(FILES)} · Šaltinių: {checked} · Įspėjimų: {len(warnings)} · Struktūrinių klaidų: {len(errors)}\\n\\n" +
            "\\n".join([f"- ⚠️ {x}" for x in warnings] + [f"- ❌ {x}" for x in errors]) +
            "\\n\\n**Pastaba:** automatinė patikra nenustato įrodymų kokybės ir nepakeičia pilno teksto ar specialisto recenzijos.\\n",
            encoding="utf-8",
        )
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
