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

Kolekcijoje yra 21 straipsnis. Pagrindinė redakcinė stiprybė – daugelyje tekstų atskiriami stebėjimo ryšiai nuo priežastingumo, laboratoriniai duomenys nuo žmonių tyrimų, o biomarkeriai nuo klinikinių baigčių. Pirminės patikros metu rastos aiškios metaduomenų ir teksto neatitiktys, bibliografijos dublikatai bei pasenę redakciniai dokumentai. Šiame PR įgyvendintos žemiau nurodytos saugios, redakcinės pataisos; medicininiai teiginiai nebuvo iš naujo patvirtinti pilno teksto auditu.

## Prioritetiniai radiniai

### P1 – verdikto ir išvados neatitikimas – pataisyta šiame PR

1. `src/content/mitai/angliavandeniai-po-18-val.md`
   - Pradinis frontmatter verdiktas buvo `is-dalies` („Iš dalies teisinga“); šiame PR pakeistas į `mitas`.
   - Galutinė išvada: „teiginys ... yra mitas“.
   - Pagrindinis teiginys yra absoliutus („po 18 val. angliavandeniai virsta riebalais“), kurį straipsnio tekstas paneigia. Ankstesnio valgymo lango galimas nedidelis metabolinis pranašumas yra susijęs niuansas, bet nėra to paties teiginio dalinis patvirtinimas.
   - Pataisa: absoliutus teiginys apie angliavandenių virtimą riebalais po 18 val. dabar turi verdiktą `mitas`; ankstesnio valgymo laiko galimas nedidelis metabolinis pranašumas paliktas kaip niuansas.

2. `src/content/mitai/obuoliu-actas-tirpdo-riebalus.md`
   - Pradinis frontmatter verdiktas buvo `is-dalies`; šiame PR pakeistas į `mitas`.
   - Galutinė išvada: „teiginys ... yra mitas“.
   - Tekstas teisingai atskiria nedidelius trumpalaikius svorio pokyčius nuo riebalų tirpdymo, tačiau verdikto etiketė ir išvada nesutampa.
   - Pataisa: teiginys „tirpdo riebalus“ dabar pažymėtas `mitas`; trumpalaikių svorio pokyčių signalas paliktas paaiškinamuoju niuansu.

### P1 – įrodymų lygio neatitikimas – pataisyta šiame PR

3. `src/content/mitai/ciberzole-gydo-vezi.md`
   - Pradinis frontmatter lygis buvo D; šiame PR pakeistas į C.
   - Svetainės D apibrėžimas: „įrodymų žmonėms nėra“.
   - Straipsnyje cituojama 2025 m. sisteminė apžvalga, apėmusi 34 RCT ir 2 580 vėžiu sergančių pacientų; tekste aprašomi ir kiti žmonių klinikiniai duomenys.
   - Straipsnio išvada – kad nėra įrodymo, jog kurkuminas išgydo vėžį ar pagerina išgyvenamumą – gali būti teisinga, tačiau tai nereiškia, kad žmonių tyrimų apskritai nėra.
   - Pataisa: lygis pakeistas į C, nes žmonių klinikinių tyrimų yra, tačiau jų kokybė, nevienalytiškumas ir tiesioginis tinkamumas vėžio gydymo veiksmingumui riboti. A–D skalės apibrėžimas nekeistas.

### P2 – pasikartojantis turinys ir bibliografija – pataisyta šiame PR

4. `src/content/mitai/kolagenas-panaikina-rauksles.md`
   - 2026 m. Batool ir kt. metaanalizė įrašyta du kartus.
   - 2026 m. Grimes ir Mahto metodologinė analizė įrašyta du kartus.
   - Pagrindiniame tekste 2026 m. Batool analizės ir Grimes / Mahto kritikos pastraipos kartojamos; vėliau vėl pateikiamas atskiras prieštaringų rezultatų suderinimo skyrius, kuriame dalis informacijos dubliuojama.
   - Pataisa: paliktas po vieną kiekvienos publikacijos įrašą; pašalintos pasikartojančios 2026 m. pastraipos. Išsaugotas jautrumo analizės rezultatas apie raukšlių baigtį ir atskiras prieštaringų rezultatų sintezės skyrius.

5. `src/content/mitai/omega-3-saugo-sirdi.md`
   - 2026 m. Abuknesha ir kt. AF metaanalizė bibliografijoje pateikta du kartus (vienas įrašas turi papildomą PMC nuorodą).
   - Pataisa: paliktas vienas AF metaanalizės įrašas su PMID, DOI ir PMC atviros prieigos nuoroda.

### P2 – redakcinės dokumentacijos neatitikimai – pataisyta šiame PR

6. `docs/mitu-sarasas.md`
   - Dokumento pavadinimas ir tekstas nurodo 20 mitų, tačiau publikuotoje kolekcijoje yra 21 straipsnis.
   - Omega-3 straipsnis sąraše neįtrauktas.
   - Pataisa: sąrašas atnaujintas iki 21 temos; Omega-3 įtrauktas atskirame širdies sveikatos skyriuje.

7. `docs/redakcijos-darbo-registras.md`
   - Dokumente aprašoma 20 straipsnių būsena ir senas 6 / 14 pasiskirstymas.
   - Dabartinis `src/data/redakcijos-registras.json` jau turi 21 įrašą, įskaitant Omega-3, ir visi jie pažymėti `redakiskai-patikslinta`. Tačiau aprašomasis dokumentas vis dar nurodo 20 straipsnių bei seną 6 / 14 pasiskirstymą.
   - Pataisa: dokumentas atnaujintas pagal dabartinį 21 įrašo JSON registrą. Paaiškinta, kad visi 21 yra redakciškai patikslinti, bet nepriklausomas pilno teksto auditas dar nepradėtas.

## Kontrolės, kurios šiuo metu atrodo tinkamos

- `src/data/nepriklausomo-audito-registras.json` apima 21 straipsnį; nė vienas pilno teksto auditas nėra klaidingai pažymėtas kaip užbaigtas.
- `src/data/recenziju-registras.json` tuščias, todėl nėra sukurto fiktyvaus gydytojo recenzento įrašo.
- Straipsnių `gydytojo_perziura.busena` išlieka `laukia`.
- Metodikos puslapyje A–D skalė aiškiai įvardyta kaip orientacinė redakcinė skalė, o ne validuotas GRADE vertinimas.
- Daugelyje peržiūrėtų straipsnių atsargiai atskiriami tarpiniai biomarkeriai nuo klinikinių baigčių ir stebėjimo sąsajos nuo priežastingumo.

## Rekomenduojama darbų seka

1. Pataisytos trys metaduomenų neatitiktys: angliavandeniai, obuolių actas ir kurkuminas.
2. Pašalinti kolageno ir Omega-3 bibliografijos / teksto dublikatai.
3. Atnaujintas 21 temų sąrašas ir redakcinio registro dokumentacija.
4. Laukiama šio PR CI, bibliografinės patikros ir gamybinio build rezultatų.
5. Kitas esminis etapas – publikacijų pilno teksto auditas pagal devynis registre numatytus kriterijus; pirmiausia onkologijos, vakcinų, jaunimo nikotino / SARM, energinių gėrimų ir vaikų melatonino temos.
6. Gydytojo recenziją žymėti tik tada, kai ją realiai atliks atitinkamos kompetencijos specialistas ir bus dokumentuotas jo sutikimas.

## Ribotumai

Šis dokumentas remiasi 2026-12-01 GitHub `main` šakos turinio patikra. Tai redakcinio nuoseklumo inventorizacija, o ne nepriklausoma medicininė ekspertizė, ne sisteminė literatūros paieška ir ne visų šaltinių pilno teksto patikra. Prieš keičiant medicininius verdiktus ar saugumo rekomendacijas, reikia tikrinti pirminius šaltinius ir, kai tikslinga, kreiptis į gydytoją specialistą.
