# Nulinio biudžeto veiklos modelis

## Pagrindinis įsipareigojimas

„Sveikatos mitai“ kuriamas kaip nemokamas visuomenės informavimo projektas. Projekto steigėjas neprisiima asmeninio įsipareigojimo finansuoti serverius, DI API, domenus, reklamas ar kitas periodines paslaugas. Šeimos ir būtinųjų išlaidų biudžetas nėra projekto finansavimo šaltinis.

Projektas auga tik pagal turimus nemokamus resursus, savanorių laiką ir patikimą finansavimą, jei toks ateityje atsirastų.

## Nemokama infrastruktūra

| Poreikis | Pradinis sprendimas | Mokamas pasirinkimas tik ateityje |
|---|---|---|
| Svetainės talpinimas | GitHub Pages | Atskiras serveris tik esant pagrįstam poreikiui |
| Kodo saugykla ir pakeitimų istorija | GitHub vieša saugykla | Nenumatoma |
| Statinės svetainės generavimas | Astro, atvirojo kodo | Nenumatoma |
| Bibliografiniai duomenys | PubMed / NCBI, Europe PMC, Crossref viešos sąsajos pagal jų sąlygas | Nenumatoma |
| Automatizuoti patikrinimai | GitHub Actions, tik stebint nemokamos kvotos ribas | Mokami vykdymai tik gavus atskirą finansavimą |
| Teiginių ir klaidų pateikimas | GitHub Issues formos | Nemokama forma tik jei atsirastų poreikis |
| DI pagalba | Rankiniu būdu naudojami prieinami įrankiai arba vietiniai atvirojo kodo modeliai, jei įranga leidžia | Mokamos API tik iš atskiro projekto biudžeto |
| Domenas | Esamas GitHub Pages adresas | Nuosavas domenas tik gavus paramą |

Nemokamų paslaugų sąlygos, kvotos ir prieinamumas gali keistis. Prieš įjungiant naują integraciją būtina patikrinti, ar ji nereikalauja kortelės, mokamo plano ar automatinio mokėjimo.

## Griežtos išlaidų taisyklės

1. Jokios mokamos prenumeratos ar API raktai, susieti su asmenine banko kortele.
2. Jokio mokamo serverio, domeno, reklamos ar debesijos plano be atskiro, aiškiai patvirtinto projekto finansavimo.
3. Nenaudoti mokamų DI API pagal nutylėjimą. DI nėra būtina sąlyga projektui veikti.
4. Jei nemokama kvota baigiasi, automatika pristabdoma – neįjungiami mokami planai.
5. Jokio automatinio mokėjimo, bandomojo laikotarpio ar paslaugos, kuri vėliau tyliai pradėtų nuskaičiuoti lėšas.
6. Nauja funkcija pirmiausia vertinama pagal tai, ar ją galima įgyvendinti be papildomų išlaidų.
7. Jei nemokamas sprendimas nepatikimas ar netinkamas, funkcija atidedama, o ne finansuojama asmeninėmis lėšomis.

## DI naudojimo principas

DI gali padėti ištraukti teiginius, sudaryti paieškos užklausas, sutvarkyti bibliografiją ir paruošti analizės juodraštį. Tačiau DI negali savarankiškai patvirtinti medicininio teiginio, paskelbti straipsnio ar apsimesti ekspertu.

Pradiniame etape galima naudoti:
- esamą rankinę paiešką PubMed, Europe PMC, Crossref ir oficialiose institucijose;
- vietinius atvirojo kodo įrankius, jei jie veikia turimoje įrangoje;
- viešai prieinamus DI įrankius tik pagal jų nemokamas sąlygas ir neįkeliant asmens ar pacientų duomenų;
- paprastus Python ir GitHub Actions skriptus bibliografinei kokybės kontrolei.

Jeigu nemokamo DI įrankio nėra arba jo kvota išnaudota, procesas tęsiamas rankiniu būdu. Niekas neturi būti skatinamas pirkti mokamą DI prieigą.

## Būsima parama ir finansinis skaidrumas

Ateityje galima priimti savanorišką paramą, tačiau tik sukūrus aiškų ir teisėtą paramos gavimo bei apskaitos būdą.

Galimos finansuojamos išlaidos:
- domenas ir patikimas talpinimas;
- serverio ar duomenų bazės išlaidos, jei jų tikrai reikia;
- prieinamos DI / paieškos API;
- nepriklausomas saugumo ar prieinamumo auditas;
- kitos tiesiogiai projektui reikalingos išlaidos.

Būtina viešai skelbti:
- gautą paramą pagal laikotarpį ir šaltinių kategorijas;
- išlaidas pagal paskirtį;
- likutį ir planuojamą panaudojimą;
- galimus interesų konfliktus ir paramos sąlygas.

Negalima leisti donorams pirkti išvadų, palankaus vertinimo, straipsnio pašalinimo ar ekspertų sprendimų. Parama nesuteikia teisės daryti įtaką medicininiam turiniui.

Prieš renkant pinigus būtina įvertinti tinkamą teisinę formą, apskaitą ir mokestines pareigas Lietuvoje. Iki tol projektas nepriima pinigų ir neprašo pervesti jų į asmeninę sąskaitą.

## Tvarumas ir darbo krūvis

- Projekto apimtis derinama prie steigėjo laisvo laiko.
- Nėra įsipareigojimo kas savaitę skelbti naują straipsnį.
- Pirmenybė teikiama esamų 20 straipsnių kokybei ir pataisymams, o ne kiekybei.
- Savanoriai patys pasirenka užduoties apimtį ir gali bet kada pasitraukti.
- Jei nėra eksperto, straipsnis aiškiai pažymimas kaip laukiantis ekspertinės peržiūros.
- Neskubama automatizuoti proceso vien dėl technologinio įspūdžio.

**Pagrindinis principas: geriau mažesnis, sąžiningas ir nemokamas projektas negu didelis projektas, kuris sukuria finansinę riziką jo steigėjui.**
