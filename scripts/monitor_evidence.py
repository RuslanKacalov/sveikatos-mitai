#!/usr/bin/env python3
"""Weekly discovery-only monitoring of recent health evidence via Europe PMC.
No clinical interpretation or automatic article updates are performed.
"""
from datetime import date, timedelta
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import json
import os
import re
import sys
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
TODAY = date.today()
SINCE = TODAY - timedelta(days=45)
OUT = Path("evidence-monitoring-report.md")
TOPICS = [
    ("angliavandeniai-po-18-val", "Meal timing and circadian metabolism", '("meal timing" OR "time-restricted eating" OR "early eating") AND (randomized OR trial OR meta-analysis)'),
    ("badavimas-isvalo-ir-atjaunina", "Fasting and autophagy", '("intermittent fasting" OR "time-restricted eating" OR fasting) AND (autophagy OR aging OR randomized)'),
    ("be-baltymu-kokteiliu-neuzauginsi-raumenu", "Protein supplementation and resistance training", '("protein supplementation" OR whey OR "plant protein") AND ("resistance training" OR muscle)'),
    ("ciberzole-gydo-vezi", "Curcumin and cancer", '(curcumin OR turmeric) AND (cancer OR oncology) AND (clinical OR trial OR review)'),
    ("detox-isvalo-toksinus", "Detox diets and cleansing products", '("detox diet" OR "detox tea" OR cleanse) AND (safety OR efficacy OR weight)'),
    ("energiniai-gerimai-nekenksmingi", "Energy drinks and adolescents", '("energy drink") AND (adolescent OR youth OR cardiovascular OR sleep)'),
    ("glitimas-kenkia-visiems", "Gluten, wheat sensitivity and fructans", '(gluten OR fructan OR "wheat sensitivity") AND (trial OR guideline OR review)'),
    ("kolagenas-panaikina-rauksles", "Collagen supplements and skin", '(collagen OR "collagen peptide") AND (skin OR wrinkle OR randomized)'),
    ("kreatinas-kenkia-inkstams", "Creatine and kidney function", '(creatine) AND (kidney OR renal OR eGFR OR safety)'),
    ("kremas-nuo-saules-sukelia-vezi", "Sunscreen and skin cancer", '(sunscreen OR "sun protection") AND (melanoma OR "skin cancer" OR randomized)'),
    ("magnis-padeda-nuo-visko", "Magnesium supplements, sleep and anxiety", '(magnesium) AND (sleep OR anxiety OR depression) AND (trial OR meta-analysis OR review)'),
    ("melatonino-galima-kiek-nori", "Melatonin safety and children", '(melatonin) AND (children OR pediatric OR adolescent) AND (safety OR trial OR review)'),
    ("nikotino-pagalveles-be-priklausomybes", "Nicotine pouches and health", '("nicotine pouch" OR "oral nicotine") AND (health OR adolescent OR dependence OR safety)'),
    ("obuoliu-actas-tirpdo-riebalus", "Apple cider vinegar and weight", '("apple cider vinegar") AND (weight OR obesity OR randomized OR trial)'),
    ("saltas-dusas-gydo-depresija", "Cold exposure, cold showers and mental health", '("cold water" OR "cold exposure" OR "cold shower") AND (depression OR mood OR mental health)'),
    ("sarm-saugus-paaugliams", "Selective androgen receptor modulators", '(SARM OR "selective androgen receptor modulator") AND (adolescent OR safety OR adverse)'),
    ("sarmine-dieta-keicia-krauja", "Alkaline diet and cancer", '("alkaline diet" OR "alkaline water" OR "dietary acid") AND cancer'),
    ("vakcinos-sukelia-autizma", "Vaccines and autism", '(vaccine OR vaccination) AND autism AND (systematic review OR cohort OR meta-analysis)'),
    ("vape-tik-garai", "E-cigarettes and health", '("electronic cigarette" OR vaping OR e-cigarette) AND (respiratory OR cardiovascular OR adolescent OR health)'),
    ("vitaminas-c-apsaugo-nuo-persalimo", "Vitamin C and common cold", '("vitamin C") AND ("common cold") AND (randomized OR systematic review OR meta-analysis)'),
]

def get_json(url, headers=None):
    req = Request(url, headers={"User-Agent": "SveikatosMitaiEvidenceMonitor/1.0", **(headers or {})})
    with urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def search_topic(slug, label, terms):
    query = f'TITLE_ABS:({terms}) AND FIRST_PDATE:[{SINCE.isoformat()} TO {TODAY.isoformat()}]'
    params = urlencode({"query": query, "format": "json", "pageSize": 8, "resultType": "core", "sort": "FIRST_PDATE_D"})
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + params
    try:
        data = get_json(url)
    except Exception as exc:
        print(f"Search failed for {slug}: {exc}", file=sys.stderr)
        return []
    items = []
    for hit in data.get("resultList", {}).get("result", []):
        pmid = hit.get("pmid")
        doi = hit.get("doi")
        pmcid = hit.get("pmcid")
        if not (pmid or doi or pmcid):
            continue
        items.append({
            "slug": slug, "topic": label, "title": hit.get("title", "Title unavailable"),
            "year": hit.get("firstPublicationDate", hit.get("pubYear", "")),
            "journal": hit.get("journalTitle", ""), "authors": hit.get("authorString", ""),
            "pmid": pmid, "doi": doi, "pmcid": pmcid,
            "url": ("https://europepmc.org/article/MED/" + pmid) if pmid else (("https://europepmc.org/article/PMC/" + pmcid) if pmcid else "https://doi.org/" + doi)
        })
    return items

def existing_identifiers():
    if not REPO or not TOKEN:
        raise RuntimeError("Missing GITHUB_REPOSITORY or GITHUB_TOKEN")
    url = f"https://api.github.com/repos/{REPO}/issues?state=all&per_page=100"
    data = get_json(url, {"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"})
    seen = set()
    for issue in data:
        if "pull_request" in issue:
            continue
        text = issue.get("body") or ""
        seen.update(re.findall(r"PMID:\s*(\d+)", text))
        seen.update(re.findall(r"DOI:\s*([^\s]+)", text))
        seen.update(re.findall(r"PMCID:\s*(PMC\d+)", text))
    return seen

def create_issue(title, body):
    payload = json.dumps({"title": title, "body": body}).encode()
    req = Request(f"https://api.github.com/repos/{REPO}/issues", data=payload, method="POST",
                  headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json", "Content-Type": "application/json", "User-Agent": "SveikatosMitaiEvidenceMonitor/1.0"})
    with urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def main():
    all_hits = []
    for slug, label, terms in TOPICS:
        all_hits.extend(search_topic(slug, label, terms))
    seen = existing_identifiers()
    new_hits = []
    for item in all_hits:
        keys = [item.get(k) for k in ("pmid", "doi", "pmcid") if item.get(k)]
        if keys and not any(k in seen for k in keys):
            new_hits.append(item)
    lines = [
        f"# Savaitinė mokslinių įrodymų paieška – {TODAY.isoformat()}",
        "",
        f"Paieškos langas: {SINCE.isoformat()} – {TODAY.isoformat()}. Aptikta {len(all_hits)} įrašų; naujų, anksčiau registre nematytų identifikatorių: {len(new_hits)}.",
        "",
        "**Svarbu:** tai tik bibliografinė naujų publikacijų paieška. Įrašai nėra automatiškai įvertinti, nepatvirtina priežastingumo ir nekeičia svetainės straipsnių. Redaktorius turi atverti šaltinį, patikrinti publikacijos būseną, visą tekstą, metodologiją ir tiesioginį aktualumą.",
        ""
    ]
    for item in new_hits:
        lines += [f"## {item['topic']}", f"- **Publikacija:** {item['title']}", f"- **Metai / žurnalas:** {item['year']} · {item['journal']}", f"- **Autoriai:** {item['authors']}", f"- **PMID:** {item['pmid'] or 'nėra'}", f"- **DOI:** {item['doi'] or 'nėra'}", f"- **PMCID:** {item['pmcid'] or 'nėra'}", f"- **Nuoroda:** {item['url']}", f"- **Susijęs straipsnis:** `{item['slug']}`", ""]
    if not new_hits:
        lines.append("Naujų, anksčiau nematytų bibliografinių identifikatorių nerasta. Tai nereiškia, kad įrodymų bazė nepasikeitė – paieška priklauso nuo terminų ir duomenų bazės indeksavimo.")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Found {len(new_hits)} not-yet-reported records.")
    if new_hits:
        body = "\n".join(lines) + "\n\n<!-- evidence-monitoring -->"
        issue = create_issue(f"Mokslinių įrodymų stebėjimas – {TODAY.isoformat()}", body)
        print(f"Created triage issue: {issue.get('html_url')}")

if __name__ == "__main__":
    main()
