# Visos svetainės mokslinio nuoseklumo auditas – 2026-12-01

## Apimtis ir metodas

Atlikta pirminė redakcinė ir struktūrinė 21 straipsnio kolekcijos peržiūra pagal `main` šakos būseną po Omega-3 atnaujinimo (commit `76826f6bb2b41b3317d235add461718220d53af6`).

Peržiūrėta:
- visų 21 straipsnio metaduomenų struktūra, teiginys, verdiktas, įrodymų lygis, santrauka, šaltinių sąrašas ir galutinė išvada;
- metodikos puslapis ir A–D / verdiktų žodynas;
- redakcijos, nepriklausomo audito, recenzijų ir viešų pataisymų registrai;
- redakciniai dokumentai apie mitų sąrašą ir darbo procesą.

Tai **pirminis nuoseklumo auditas**, ne visų 21 straipsnio cituojamų publikacijų pilno teksto metodologinis auditas. Šaltinio įrašas su `patikrinta: true` savaime neįrodo, kad perskaitytas visas straipsnis ar nepriklausomai patikrinti visi jo rezultatai. Nepriklausomo audito registre visi 21 straipsnis tebėra `nepradetas`, visi devyni pilno teksto / metodologijos kriterijai nepažymėti; recenzijų registras tuščias, o straipsnių gydytojo peržiūra – `laukia`. Šios būsenos sąmoningai nekeičiamos.

## Santrauka

Kolekcijoje yra 21 straipsnis. Pagrindinė redakcinė stiprybė – daugelyje tekstų atskiriami stebėjimo ryšiai nuo priežastingumo, laboratoriniai duomenys nuo žmonių tyrimų, o biomarkeriai nuo klinikinių baigčių. Vis dėlto rastos kelios aiškios metaduomenų ir teksto neatitiktys, bibliografijos dublikatai bei pasenę redakciniai dokumentai.

## Prioritetiniai radiniai

### P1 – verdikto ir išvados neatitikimas

1. `src/content/mitai/angliavandeniai-po-18-val.md`
   - Frontmatter verdiktas: `is-dalies` („Iš dalies teisinga“).
   - Galutinė išvada: „teiginys ... yra mitas“.
   - Pagrindinis teiginys yra absoliutus („po 18 val. angliavandeniai virsta riebalais“), kurį straipsnio tekstas paneigia. Ankstesnio valgymo lango galimas nedidelis metabolinis pranašumas yra susijęs niuansas, bet nėra to paties teiginio dalinis patvirtinimas.
   - Veiksmas: redakciškai nuspręsti, ar verdiktą keisti į `mitas`, ar performuluoti pagrindinį teiginį ir išvadą taip, kad jie atitiktų `is-dalies`. Rekomenduojama išlaikyti aiškų skirtumą tarp konkretaus 18:00 mito ir valgymo laiko niuanso.

2. `src/content/mitai/obuoliu-actas-tirpdo-riebalus.md`
   - Frontmatter verdiktas: `is-dalies`.
   - Galutinė išvada: „teiginys ... yra mitas“.
   - Tekstas teisingai atskiria nedidelius trumpalaikius svorio pokyčius nuo riebalų tirpdymo, tačiau verdikto etiketė ir išvada nesutampa.
   - Veiksmas: suderinti verdiktą su tiksliai suformuluotu teiginiu. Jei teiginys lieka „tirpdo riebalus“, rekomenduojamas `mitas`; galimi trumpalaikiai svorio pokyčiai turi likti paaiškinamuoju niuansu.

### P1 – įrodymų lygio neatitikimas

3. `src/content/mitai/ciberzole-gydo-vezi.md`
   - Frontmatter lygis: D.
   - Svetainės D apibrėžimas: „įrodymų žmonėms nėra“.
   - Straipsnyje cituojama 2025 m. sisteminė apžvalga, apėmusi 34 RCT ir 2 580 vėžiu sergančių pacientų; tekste aprašomi ir kiti žmonių klinikiniai duomenys.
   - Straipsnio išvada – kad nėra įrodymo, jog kurkuminas išgydo vėžį ar pagerina išgyvenamumą – gali būti teisinga, tačiau tai nereiškia, kad žmonių tyrimų apskritai nėra.
   - Veiksmas: persvarstyti lygį pagal esamą A–D apibrėžimą (tikėtina C, jei žmonių duomenys iš tiesų maži / nevienalyčiai / metodologiškai riboti) arba patikslinti skalės apibrėžimą, atskiriant „nėra tyrimų su žmonėmis“ nuo „nėra patikimų veiksmingumo įrodymų“. Vien dėl šio straipsnio negalima tyliai keisti visos skalės.

### P2 – pasikartojantis turinys ir bibliografija

4. `src/content/mitai/kolagenas-panaikina-rauksles.md`
   - 2026 m. Batool ir kt. metaanalizė įrašyta du kartus.
   - 2026 m. Grimes ir Mahto metodologinė analizė įrašyta du kartus.
   - Pagrindiniame tekste 2026 m. Batool analizės ir Grimes / Mahto kritikos pastraipos kartojamos; vėliau vėl pateikiamas atskiras prieštaringų rezultatų suderinimo skyrius, kuriame dalis informacijos dubliuojama.
   - Veiksmas: palikti po vieną bibliografinį įrašą ir vieną aiškią, nuoseklią rezultatų sintezę. Išsaugoti svarbų jautrumo analizės skaičių apie raukšlių baigtį.

5. `src/content/mitai/omega-3-saugo-sirdi.md`
   - 2026 m. Abuknesha ir kt. AF metaanalizė bibliografijoje pateikta du kartus (vienas įrašas turi papildomą PMC nuorodą).
   - Veiksmas: sujungti į vieną įrašą, išsaugant PMID, DOI ir atviros prieigos nuorodą.

### P2 – redakcinės dokumentacijos neatitikimai

6. `docs/mitu-sarasas.md`
   - Dokumento pavadinimas ir tekstas nurodo 20 mitų, tačiau publikuotoje kolekcijoje yra 21 straipsnis.
   - Omega-3 straipsnis sąraše neįtrauktas.
   - Veiksmas: atnaujinti sąrašą iki 21 ir įtraukti Omega-3 arba aiškiai pažymėti, kad dokumentas yra istorinis pradinis 20 temų sąrašas.

7. `docs/redakcijos-darbo-registras.md`
   - Dokumente aprašoma 20 straipsnių būsena ir senas 6 / 14 pasiskirstymas.
   - Dabartinis `src/data/redakcijos-registras.json` jau turi 21 įrašą, įskaitant Omega-3, ir visi jie pažymėti `redakiskai-patikslinta`. Tačiau aprašomasis dokumentas vis dar nurodo 20 straipsnių bei seną 6 / 14 pasiskirstymą.
   - Veiksmas: suderinti dokumentą ir registrą su dabartine 21 straipsnio kolekcija. Aiškiai atskirti redakcinį patikslinimą nuo nepriklausomo audito ir gydytojo recenzijos.

## Kontrolės, kurios šiuo metu atrodo tinkamos

- `src/data/nepriklausomo-audito-registras.json` apima 21 straipsnį; nė vienas pilno teksto auditas nėra klaidingai pažymėtas kaip užbaigtas.
- `src/data/recenziju-registras.json` tuščias, todėl nėra sukurto fiktyvaus gydytojo recenzento įrašo.
- Straipsnių `gydytojo_perziura.busena` išlieka `laukia`.
- Metodikos puslapyje A–D skalė aiškiai įvardyta kaip orientacinė redakcinė skalė, o ne validuotas GRADE vertinimas.
- Daugelyje peržiūrėtų straipsnių atsargiai atskiriami tarpiniai biomarkeriai nuo klinikinių baigčių ir stebėjimo sąsajos nuo priežastingumo.

## Rekomenduojama darbų seka

1. Ištaisyti trijų aiškių turinio / verdikto / lygio neatitikčių sprendimus: angliavandeniai, obuolių actas, kurkuminas.
2. Pašalinti kolageno ir Omega-3 bibliografijos / teksto dublikatus.
3. Atnaujinti 20 → 21 temų ir redakcinio registro dokumentaciją.
4. Paleisti visus CI, turinio schemos, bibliografijos ir gamybinio build patikrinimus.
5. Atskirame etape atlikti tikrą publikacijų pilno teksto auditą pagal devynis registre numatytus kriterijus; pirmiausia – onkologijos, vakcinų, jaunimo nikotino / SARM, energinių gėrimų ir vaikų melatonino temas.
6. Gydytojo recenziją žymėti tik tada, kai ją realiai atliks atitinkamos kompetencijos specialistas ir bus dokumentuotas jo sutikimas.

## Ribotumai

Šis dokumentas remiasi 2026-12-01 GitHub `main` šakos turinio patikra. Tai redakcinio nuoseklumo inventorizacija, o ne nepriklausoma medicininė ekspertizė, ne sisteminė literatūros paieška ir ne visų šaltinių pilno teksto patikra. Prieš keičiant medicininius verdiktus ar saugumo rekomendacijas, reikia tikrinti pirminius šaltinius ir, kai tikslinga, kreiptis į gydytoją specialistą.
