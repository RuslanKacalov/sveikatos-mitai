# Savaitinis mokslinių įrodymų stebėjimas

## Ką sistema daro

Kiekvieną pirmadienį GitHub Actions paleidžia nemokamą paiešką Europe PMC duomenų bazėje pagal 20 svetainės temų. Ieškoma naujų publikacijų per slenkantį 45 dienų laikotarpį. Sistema surenka bibliografinius metaduomenis (pavadinimą, autorius, žurnalą, metus, PMID, DOI, PMCID) ir susieja įrašą su atitinkamu svetainės straipsniu.

Jeigu randama identifikatorių, kurių nėra ankstesniuose stebėjimo pranešimuose, sukuriamas GitHub Issue redaktoriaus triage. Kiekvieno paleidimo ataskaita išsaugoma kaip 90 dienų artefaktas.

## Ko sistema nedaro

- Nevertina, ar naujas tyrimas yra kokybiškas, patikimas ar kliniškai svarbus.
- Neatskiria automatiškai patikimų išvadų nuo klaidinančių antraščių.
- Neatsisiunčia ir nekopijuoja mokamų pilnų publikacijų.
- Nekeičia straipsnių, verdiktų, įrodymų lygio ar recenzijų būsenų.
- Nepublikuoja automatinės medicininės išvados.

## Redaktoriaus triage

Kiekvieną naują kandidatą reikia:
1. Atverti Europe PMC / PubMed / DOI nuorodoje.
2. Patikrinti, ar publikacija nėra atšaukta, pataisyta ar pažymėta susirūpinimo pareiškimu.
3. Nustatyti tyrimo tipą, populiaciją, imtį, trukmę, baigtis ir finansavimą.
4. Perskaityti visą tekstą, jei jis teisėtai ir nemokamai prieinamas (pvz., Europe PMC Open Access); jei prieinama tik santrauka, tai aiškiai pažymėti.
5. Įvertinti, ar publikacija tiesiogiai susijusi su konkrečiu svetainės teiginiu.
6. Tik po žmogaus sprendimo atnaujinti audito registrą ar straipsnį; jei reikia, perduoti atitinkamos srities recenzentui.

## Apribojimai ir nemokamumas

Naudojamas Europe PMC viešas paieškos API ir GitHub Actions / GitHub Issues. Nereikia API rakto, mokamo serverio ar mokamos DI paslaugos. Jei GitHub nemokama kvota išnaudojama, automatizacija gali sustoti; jokio mokamo plano automatiškai aktyvuoti nereikia. Paieškos terminai yra orientaciniai, todėl sistema gali nepastebėti publikacijų, kuriose vartojama kita terminija.

## Kaip vertinti rezultatą

„Naujų publikacijų nerasta“ reiškia tik tai, kad pagal nustatytas užklausas ir paieškos langą nerasta naujų bibliografinių įrašų. Tai nėra įrodymas, kad neatsirado naujų žinių.
