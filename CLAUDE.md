# Sveikatos mitai: instrukcijos Claude Code

Ne pelno projektas: sveikatos teiginių (ypač influencerių) tikrinimas pagal mokslinius tyrimus, lietuvių kalba, pirmiausia jaunimui. Autorius nėra programuotojas: aiškink paprastai, lietuviškai.

## Technologijos

- Astro 5 statinė svetainė (`npm run dev`, `npm run build`). Talpinama GitHub Pages (`.github/workflows/deploy.yml`), `base` yra `/sveikatos-mitai`.
- Mitai: `src/content/mitai/*.md`, schema `src/content.config.ts`, aprašymas `docs/kaip-prideti-mita.md`.
- Tyrimų paieška (`src/pages/tyrimai.astro`) veikia lankytojo naršyklėje per Europe PMC API. Serverio ir DI kaštų nėra.
- Svarbūs dokumentai: `docs/verslo-idejos-analize.md` (teisinės rizikos), `docs/nemokamo-di-planas.md` (etapai), `docs/mitu-sarasas.md`.

## Privalomos turinio taisyklės

1. **Jokių išgalvotų šaltinių.** Kiekvienas PMID / DOI turi būti patikrintas (PubMed, Crossref ar oficialus leidėjo puslapis), kad egzistuoja ir sako tai, kas parašyta. Jei nepavyko patikrinti, `patikrinta: false` arba šaltinio nedėti.
2. **Vertiname teiginius, ne žmones.** Jokių influencerių vardų, profilių, ekrano nuotraukų (šmeižto ir autorių teisių rizika).
3. **Ne medicinos priemonė.** Jokių asmeninių diagnozių, gydymo ar dozavimo patarimų konkrečiam žmogui, jokio asmens sveikatos duomenų interpretavimo. Tik bendra informacija ir „aptarkite su gydytoju“.
4. Nauji mitai visada su `gydytojo_perziura.busena: laukia`. Žymą `patvirtinta` keičia tik autorius, gavęs gydytojo patvirtinimą.
5. Jautrios temos (valgymo sutrikimai, savižudybė, savęs žalojimas, narkotikai): `jautri_tema: true`, rašyti atsargiai, be metodų aprašymų.
6. Kalba paprasta (suprantama 16 metų žmogui), be moralizavimo. Skirti „nepatvirtinta“ (trūksta įrodymų) nuo „mitas“ (įrodymai prieštarauja).
7. Atšauktų tyrimų nenaudoti. Pirmenybė sisteminėms apžvalgoms ir metaanalizėms, tyrimams su žmonėmis.

## Produkto ribos (iš analizės)

- Nedaryti sveikatos profilio, medicininių dokumentų įkėlimo ar asmeninių rekomendacijų (MDR rizika).
- Jokios reklamos ar partnerysčių su gamintojais.
- Nesaugoti lankytojų paieškų. Nedėti sekimo slapukų.
- Mokamas DI kol kas nenaudojamas. Jį įjungus (etapas 1), naudoti pigiausią modelį su griežtu mėnesio limitu.

## Techninės pastabos

- Mito failo viršutinėje dalyje (YAML) tekstą, kuriame yra dvitaškis su tarpu („: “), būtina rašyti kabutėse, kitaip `npm run build` nepavyks.
- Po naujų mitų visada paleisti `npm run build` ir patikrinti visus PMID / DOI per PubMed API (eutils.ncbi.nlm.nih.gov).
