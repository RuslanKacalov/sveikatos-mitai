# Redakcijos darbo registras ir būsenų valdymas

## Tikslas
Šis dokumentas apibrėžia, kaip kiekvienas skaitytojo pasiūlymas, straipsnio auditas ir pataisymas tampa atsekama redakcine užduotimi. Tai vidinis darbo procesas; viešai skelbiame tik patikrintą informaciją ir neskelbiame privačių pateikėjų ar recenzentų duomenų be sutikimo.

## Viena užduotis – vienas GitHub Issue
Kiekvienam naujam teiginiui, straipsnio auditui, šaltinio įspėjimui ar pataisymui kuriamas atskiras GitHub Issue pagal šabloną „Redakcinė užduotis“. Jei tai skaitytojo pateikimas, susieti jo Issue, o ne kopijuoti asmens duomenis.

Kiekvienoje užduotyje turi būti:
- straipsnio ID arba tikslus tikrinamas teiginys;
- užduoties tipas ir prioritetas;
- atsakingas redaktorius;
- tikrinimo data ir paieškos užklausa;
- naudoti šaltiniai su PMID / DOI / URL;
- prieiga prie pilno teksto (taip / ne);
- išvada ir likę neaiškumai;
- ar reikalingas ekspertas, kokios kompetencijos;
- sprendimas, data ir viešo pakeitimo nuoroda (jei publikuota).

Niekada neįrašyti paciento duomenų, sveikatos istorijų, privačių žinučių, asmens kodų ar nereikalingų pateikėjų kontaktų.

## Būsenų eiga
1. **Gauta** – užduotis užregistruota, dar neįvertinta.
2. **Pirminė atranka** – tikrinamas teiginio aiškumas, aktualumas, dubliavimas ir galimos žalos prioritetas.
3. **Šaltinių paieška** – renkamos publikacijos ir gairės; registruojamos paieškos datos, užklausos ir bibliografiniai ID.
4. **Redaktoriaus patikra** – tikrinamas pilnas tekstas, metodai, imtis, skaičiai, statistika, apribojimai, finansavimas ir publikacijos būsena.
5. **Eksperto recenzija** – jei reikalinga, užduotis siunčiama atitinkamos kompetencijos specialistui. Kol nėra realios dokumentuotos recenzijos, gydytojo patvirtinimo žyma nenaudojama.
6. **Pataisos / paruošta** – įgyvendinamos pastabos, tikrinama, ar išvada neperžengia įrodymų.
7. **Paskelbta / uždaryta** – viešas straipsnis atnaujintas, o reikšmingas pakeitimas įtrauktas į `src/data/pataisymai.json`.
8. **Atmesta / sujungta** – pateikiamas trumpas pagrindimas arba susiejama su jau vykdoma užduotimi.

Būsena nėra kokybės žyma. „Šaltinių paieška“ nereiškia, kad teiginys patvirtintas; „redaktoriaus patikrinta“ nereiškia gydytojo recenzijos.

## Prioritetai
- **Skubus:** galimas tiesioginis pavojus, gydymo nutraukimo raginimas, pavojingos medžiagos ar skubios pagalbos atidėjimas.
- **Aukštas:** vaistai, vakcinos, vaikų sveikata, onkologija, nėštumas ar plačiai plintantis teiginys, galintis paveikti sprendimus.
- **Įprastas:** kiti patikrinami teiginiai.

Prioritetą nustato redaktorius; jis neapibrėžia verdikto.

## Privalomas redaktoriaus kontrolinis sąrašas
- [ ] Teiginys suformuluotas tiksliai ir patikrinamai.
- [ ] Paieškos užklausa ir paieškos data užregistruotos.
- [ ] PMID / DOI / pavadinimas / autoriai / metai / leidinys sutikrinti.
- [ ] Patikrinta, ar nėra atšaukimo, pataisymo ar susirūpinimo pranešimo.
- [ ] Svarbūs skaičiai sutikrinti su pilnu tekstu ar lentelėmis; jei pilno teksto nėra, tai aiškiai pažymėta.
- [ ] Atskirtas stebėjimo ryšys nuo priežastingumo; OR, RR ir HR nepainioti.
- [ ] Nurodyta populiacija, imtis, trukmė, apribojimai ir finansavimo / interesų konfliktų kontekstas.
- [ ] Įvertinta galima žala ir poreikis ekspertui.
- [ ] Verdiktas ir įrodymų lygis neperžengia šaltinių.
- [ ] Reikšmingas pakeitimas įrašytas į viešą pakeitimų registrą.

## Viešas pakeitimų registras
Viešai skelbiame tik reikšmingus turinio pakeitimus: ką pakeitėme, kodėl ir kuriam straipsniui. Rašybos korekcijos atskirai neregistruojamos. Įrašai saugomi `src/data/pataisymai.json`; įrašą reikia pridėti tame pačiame pakeitime, kuriuo atnaujinamas straipsnis.

## Esama 21 straipsnio būsena
Viešas registras `src/data/redakcijos-registras.json` apima visus 21 publikuotą straipsnį; visi jie pažymėti **redakciškai patikslinta**. Ši būsena aprašo redakcinę pažangą ir nėra pilnas mokslinis auditas.

Atskiras `src/data/nepriklausomo-audito-registras.json` rodo, kad visų 21 straipsnio pilno teksto / metodologinis auditas dar nepradėtas. Tai nėra prieštaravimas: redakcinis patikslinimas ir nepriklausomas auditas yra skirtingi procesai.

Gydytojo recenzijos būseną svetainė ima iš kiekvieno straipsnio frontmatter. Nė vienas straipsnis negali būti žymimas „Patikrinta gydytojo“ be realios, dokumentuotos recenzijos ir recenzento sutikimo.

## Nemokamo veikimo taisyklė
Procesas veikia per viešą GitHub saugyklą, Issues ir esamus GitHub Actions. Jokių mokamų API, serverių ar prenumeratų nepridedame. Jei nemokamos kvotos baigiasi, automatika pristabdoma; rankinis procesas lieka galimas.
