# Automatizuotas sveikatos teiginių priėmimo ir patikros srautas

## Tikslas

Sumažinti rankinio darbo kiekį, kai skaitytojas pateikia sveikatos teiginį, nuorodą į straipsnį ar viešą įrašą. Automatizacija turi padėti surinkti ir sutvarkyti informaciją, bet negali savarankiškai paskelbti medicininės išvados.

## Siūlomas procesas

1. **Pateikimas.** Skaitytojas įveda konkretų teiginį, šaltinio nuorodą, datą ir kontekstą. Prašoma nesiųsti paciento duomenų ar privačių susirašinėjimų.
2. **Automatinis ištraukimas.** DI pasiūlo vieną ar kelis patikrinamus teiginius, atskiria nuomonę nuo faktinio teiginio ir pažymi, jei reikia žmogaus patikslinimo.
3. **Klasifikavimas.** Priskiriama tema (vaistai, vakcinos, onkologija, mityba, papildai ir kt.), auditorija ir galimos žalos lygis.
4. **Šaltinių paieška.** Paieškos modulis ieško PubMed/Europe PMC, Crossref, Cochrane ir oficialiose sveikatos institucijose. Išsaugoma paieškos data, paieškos užklausa ir rastų šaltinių bibliografiniai duomenys.
5. **Įrodymų santrauka.** DI parengia juodraštį: tyrimo tipas, populiacija, imtis, rezultatai, ribotumai ir ar tyrimas tiesiogiai atsako į teiginį. Kiekvienas skaičius turi turėti šaltinio nuorodą.
6. **Žmogaus patikra.** Redaktorius patikrina šaltinius ir DI santrauką. Didelės rizikos temoms būtina atitinkamos srities eksperto peržiūra prieš publikuojant.
7. **Sprendimas.** Teiginys gali būti: patvirtintas, iš dalies teisingas, klaidinantis, nepagrįstas, paneigtas arba nepakankamai ištirtas. Statusas turi turėti paaiškinimą.
8. **Viešinimas ir atnaujinimas.** Publikuojama išvada, šaltiniai, tikrinimo data, recenzentų statusas ir pakeitimų istorija. Vėliau periodiškai tikrinama, ar atsirado naujų svarbių įrodymų.

## Saugikliai

- DI negali pats suteikti gydytojo patvirtinimo ar recenzento statuso.
- DI negali generuoti neegzistuojančių DOI, PMID, citatų, tyrimų skaičių ar išvadų.
- Neradus viso teksto, aiškiai pažymima, kad vertinimas atliktas pagal santrauką ar kitą prieinamą informaciją.
- Tyrimų tipas savaime nenulemia įrodymų patikimumo; vertinamas dizainas, šališkumas, tikslumas, tiesioginis pritaikomumas ir rezultatų nuoseklumas.
- Skubūs ar potencialiai pavojingi teiginiai nukreipiami žmogaus redaktoriui, nepublikuojami automatiškai.
- Asmens sveikatos duomenys nepriimami. Įrankis nėra skirtas diagnozei ar gydymo rekomendacijoms.
- API raktai laikomi serverio aplinkos kintamuosiuose, niekada ne viešame GitHub kode ar naršyklėje.
- Visos automatinės išvados žymimos kaip DI parengtas juodraštis iki žmogaus patikros.

## Techninė architektūra – etapais

### 1 etapas: be papildomo serverio

- Naudoti esamas GitHub Issue formas teiginiams ir klaidoms surinkti.
- Bibliografinius duomenis tikrinti suplanuotu GitHub Actions darbu.
- Redaktorius rankiniu būdu perkelia patvirtintus teiginius į straipsnių darbo sąrašą.
- Šis etapas pigus, bet DI teiginio ištraukimas dar nėra automatinis.

### 2 etapas: pusiau automatinis asistentas

- Sukurti atskirą serverio funkciją (pvz., Cloudflare Worker ar serverless funkciją).
- Priimti pateiktą viešą URL ir teiginį; ištraukti tik viešai prieinamą turinį pagal svetainių taisykles.
- Paleisti DI teiginio ištraukimo ir klasifikavimo žingsnį.
- Ieškoti šaltinių per Europe PMC/PubMed ir Crossref API.
- Sugeneruoti redaktoriui peržiūros juodraštį, bet nieko automatiškai nepublikuoti.

### 3 etapas: vieša faktų tikrinimo lenta

- Būsenos: gauta, reikia patikslinti, šaltiniai renkami, redaktoriaus peržiūra, eksperto peržiūra, publikuota, atmesta.
- Kiekvienam teiginiui saugoti šaltinius, versijas, peržiūrų istoriją ir atsakingo redaktoriaus sprendimą.
- Viešai rodyti tik patikrintus įrašus ir aiškiai nurodyti nebaigtų patikrų būseną.

## Minimalūs priėmimo laukai

- Tikslus teiginys (viena mintis, kurią galima patikrinti).
- Kur ir kada jis pastebėtas (vieša nuoroda ir data).
- Kam jis gali būti aktualus (pvz., vaikams, nėščiosioms, bendrai populiacijai).
- Kodėl gali būti žalingas arba svarbus.
- Pateikėjo pasirinktinai nurodytas papildomas kontekstas.

## Kokybės metrikos

- Kiek pateiktų teiginių sulaukė žmogaus peržiūros.
- Kiek laiko vidutiniškai užtrunka triage.
- Kiek automatiškai rastų šaltinių buvo patvirtinti redaktoriaus.
- Kiek DI ištraukimo klaidų pastebėta.
- Kiek straipsnių atnaujinta dėl naujų įrodymų.
- Kiek straipsnių turi tikrą dokumentuotą eksperto peržiūrą.

Svarbiausia metrika nėra pateiktų mitų kiekis. Tai – patikimai patikrintų ir skaidriai atnaujinamų teiginių dalis.
