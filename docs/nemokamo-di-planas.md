# Kaip pradėti be išlaidų (arba beveik be jų)

*Parengta: 2026-11-30. Tikslas: misija turi veikti, kol nėra finansavimo, ir augti, kai jo atsiras.*

## Svarbiausia mintis

Brangiausia dalis yra ne paieška, o **DI, kuris skaito tyrimus ir rašo paaiškinimą**. Tyrimų paieška jau dabar nemokama.

| Dalis | Ar nemokama? |
|---|---|
| Tyrimų paieška: PubMed, Europe PMC, ClinicalTrials.gov, Crossref (+ atšaukti straipsniai), OpenAlex, Semantic Scholar | ✅ Visiškai nemokama, oficialios API |
| Svetainės talpinimas: GitHub Pages, Cloudflare Pages | ✅ Nemokama |
| Paieška archyve (pvz., Pagefind, veikia naršyklėje) | ✅ Nemokama |
| DI paaiškinimai realiu laiku | ⚠️ Kainuoja, bet galima labai mažai (žr. žemiau) |

Bendrosios paieškos sistemos (Google, Bing) API **netinka**: jos mokamos arba uždaromos, o rezultatai yra interneto puslapiai, ne moksliniai tyrimai.

## Idėjos

### 1. „Statinis archyvas“: DI naudojamas tik ruošiant turinį (0 €)
Autorius su **savo jau turima Claude prenumerata** (Claude Code) paruošia mitų patikrinimus: paieška PubMed → santrauka → įrodymų lygis → nuorodos. Gydytojas peržiūri. Rezultatas skelbiamas kaip paprasta svetainė.
- Lankytojams DI nenaudojamas, todėl kiekvienas apsilankymas kainuoja 0 €.
- Didžiausia kokybė: kiekvieną atsakymą patikrina gydytojas.
- Minusas: vartotojas negali patikrinti **savo** teiginio iš karto, tik tai, kas jau archyve.
- Tai taip pat geriausias pagrindas SEO, socialinių tinklų vaizdo įrašams ir grantų paraiškoms.

### 2. Gyva tyrimų paieška be DI (0 €)
Laukelis „Ieškok tyrimų“: svetainė pati užklausia Europe PMC / PubMed ir parodo rezultatus, surūšiuotus pagal įrodymų lygį (sisteminės apžvalgos ir RCT viršuje, gyvūnų tyrimai pažymėti, atšaukti straipsniai paslėpti).
- Be DI, todėl 0 €. Lietuvišką užklausą į anglų kalbą galima versti paprastu raktažodžių žodynu, kurį sudarome iš anksto (pvz., „ciberžolė“ → *curcumin*).
- Minusas: rezultatai anglų kalba, be paprasto paaiškinimo.

### 3. „Paklausk savo DI“ mygtukas (0 €)
Svetainė suranda tikrus tyrimus ir paruošia **paruoštą užklausą** su šaltiniais ir griežtomis taisyklėmis („cituok tik šiuos tyrimus, nurodyk įrodymų lygį…“). Vartotojas ją nukopijuoja į savo nemokamą ChatGPT, Gemini ar Claude.
- DI kaštus padengia pats vartotojas (nemokamai), o mes užtikriname, kad DI remtųsi tikrais tyrimais.
- Minusas: mažiau patogu, rezultato kokybės nekontroliuojame.

### 4. Pigiausias DI modelis su griežtu biudžetu (~1–5 €/mėn.)
Claude Haiku 5.5 kainuoja 0,10 $ / 0,50 $ už milijoną žetonų. Vienas teiginio patikrinimas su tyrimų santraukomis kainuoja **~0,002–0,003 $**:
- 1 000 patikrinimų per mėnesį ≈ **2–3 $**
- 10 000 patikrinimų per mėnesį ≈ **20–30 $**

Apsaugos: API paskyroje nustatomas **mėnesio išlaidų limitas** (pvz., 5 $); populiarūs teiginiai imami iš archyvo talpyklos; dienos limitas vienam žmogui. Kai biudžetas baigiasi, svetainė automatiškai pereina prie 1–3 idėjų.

### 5. Nemokami DI planai: tik atsargiai
Kai kurie teikėjai turi nemokamus API planus (Mistral, Groq, OpenRouter nemokami modeliai, Cloudflare Workers AI dienos limitas, Google Gemini).
- **Rizika:** nemokamuose planuose duomenys dažnai naudojami modeliams mokyti, o kai kurie (pvz., Gemini nemokamas planas) gali būti **neprieinami ES**. Sveikatos klausimams tai netinka.
- Jei naudoti, tai tik **anonimiškiems teiginių tekstams** (ne vartotojų klausimams apie save), ir tik perskaičius sąlygas.
- Lietuvių kalbos kokybė mažesniuose atviruose modeliuose dažnai prasta.

### 6. Kreditai ne pelno organizacijoms ir startuoliams (0 €, reikia paraiškų)
Įregistravus VšĮ / asociaciją, galima kreiptis dėl:
- DI teikėjų programų ne pelno organizacijoms ir tyrimams (Anthropic, Google, Microsoft, AWS turi tokių programų; sąlygas reikia pasitikrinti);
- debesų kreditų startuoliams (AWS Activate, Google for Startups, Microsoft for Startups);
- „TechSoup“ tipo nuolaidų nevyriausybinėms organizacijoms.

Vien kreditų dažnai užtenka pirmiems 1–2 metams.

## Rekomenduojamas kelias

| Etapas | Kas veikia | Kaina |
|---|---|---|
| **0: dabar** | Idėjos 1 + 2 + 3: statinis mitų archyvas (paruošta su Claude Code, patikrinta gydytojo), gyva tyrimų paieška, mygtukas „Paklausk savo DI“ | **0 €** (tik domenas ~10 €/metus, nebūtina) |
| **1: kai atsiras 5–20 €/mėn.** (parama, 1,2 % GPM) | + Idėja 4: gyvas teiginių tikrinimas su Haiku 5.5 ir griežtu limitu | ~1–20 €/mėn. |
| **2: grantai / kreditai** | Galingesnis modelis sudėtingiems klausimams, ekrano nuotraukų tikrinimas, temų prenumeratos, kitos kalbos | pagal finansavimą |

Architektūra iš karto kuriama taip, kad DI dalį būtų galima įjungti vienu nustatymu, nieko neperrašant.
