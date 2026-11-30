# Naujo sveikatos teiginio tikrinimo procesas

## 1. Priėmimas

Nauji teiginiai priimami per GitHub Issue formą „Pasiūlyti naują teiginį tikrinimui“. Reikalaujama tikslios teiginio formuluotės; nuoroda į viešą šaltinį ir papildomas kontekstas pageidautini, bet neprivalomi.

Neskelbiami asmens sveikatos duomenys, privačios žinutės ar informacija, kuri galėtų identifikuoti pacientą.

## 2. Pirminė atranka

Redaktorius įvertina:
- ar teiginys susijęs su sveikata ir yra patikrinamas;
- ar jis jau nėra archyve;
- ar jis aktualus ir gali daryti įtaką sveikatos sprendimams;
- ar yra pakankamai konteksto ir viešų šaltinių;
- ar reikalingas skubus saugumo perspėjimas.

Prioritetas:
- **Skubus:** teiginys gali paskatinti atsisakyti veiksmingo gydymo, vartoti pavojingą medžiagą ar atidėti skubią pagalbą.
- **Aukštas:** plačiai plintantis teiginys apie vaistus, vakcinas, vaikų sveikatą ar rimtą ligą.
- **Įprastas:** kiti populiarūs, bet mažesnės tiesioginės rizikos teiginiai.

Prioritetas nereiškia, kad teiginys jau įvertintas kaip klaidingas.

## 3. Mokslinė paieška

- Ieškoma sisteminių apžvalgų, metaanalizių, klinikinių gairių ir kokybiškų pirminių tyrimų.
- Ieškoma PubMed / Europe PMC, Cochrane, oficialiose sveikatos institucijose ir leidėjų puslapiuose.
- Patikrinami PMID, DOI, pavadinimas, autoriai, metai ir publikacijos būsena.
- Ieškoma pataisymų, atšaukimų ir interesų konfliktų.
- Jei nėra žmonių tyrimų, tai aiškiai nurodoma.

## 4. Įrodymų interpretavimas

Kiekvienam svarbiam teiginiui nustatoma:
- kokia populiacija tirta;
- koks tyrimo dizainas;
- kiek dalyvių ir kiek truko stebėjimas;
- kokie absoliutūs ir santykiniai rezultatai;
- pasikliautinieji intervalai ir statistinis tikrumas;
- klinikinė reikšmė;
- šališkumo rizika ir finansavimas;
- kokie duomenys prieštarauja arba riboja išvadą.

Stebėjimo ryšiai nepateikiami kaip priežastinis poveikis. Vien tyrimo tipas nenulemia įrodymų kokybės.

## 5. Redakcinis projektas ir recenzija

DI gali padėti parengti pirminę santrauką, tačiau kiekvienas šaltinis ir svarbus skaičius tikrinamas žmogaus. Jautrių temų ir didelės rizikos teiginių projektas siunčiamas atitinkamos srities specialistui. Kol recenzija neatlikta, gydytojo patvirtinimo žyma nenaudojama.

## 6. Publikavimas ir stebėsena

- Prie straipsnio pateikiamas verdiktas, įrodymų ribos, šaltiniai ir paskutinio atnaujinimo data.
- Reikšmingi pakeitimai įrašomi į viešą pakeitimų istoriją.
- Bibliografiniai identifikatoriai tikrinami automatizuotai kas savaitę.
- Nauji teiginiai peržiūrimi redaktoriaus; socialinių tinklų turinys automatiškai neperpublikuojamas ir nėra laikomas patvirtintu faktu.

## 7. Atsakymas pasiūlymo autoriui

Issue pažymima kaip priimta, atmesta arba sujungta su esamu įrašu, pateikiant trumpą paaiškinimą. Pasiūlymo pateikimas negarantuoja, kad straipsnis bus sukurtas.

## Redakcinės užduoties registravimas

Kiekvienam pilnam auditui, šaltinio įspėjimui, recenzijai ar reikšmingam pataisymui naudokite GitHub Issue šabloną „Redakcinė užduotis“. Vienas Issue = viena aiški užduotis. Privalomi darbo laukai, būsenos, prioritetai ir kokybės kontrolinis sąrašas aprašyti `docs/redakcijos-darbo-registras.md`. Užduoties uždarymas nėra automatinis viešas patvirtinimas: viešas pataisymas įrašomas tik tada, kai straipsnis iš tiesų atnaujintas ir pridėtas į `src/data/pataisymai.json`.
