# Kaip pridėti naują mitą

## Greitas būdas (su Claude Code)

Parašykite Claude Code, pvz.:

> Paruošk naują mitą: „Kolageno papildai panaikina raukšles“. Laikykis CLAUDE.md taisyklių.

Claude suras tyrimus, patikrins nuorodas ir sukurs failą. Jūs perskaitote, o vėliau rodote gydytojui.

## Kur yra failai

Kiekvienas mitas yra atskiras failas aplanke `src/content/mitai/`. Failo pavadinimas tampa adresu, pvz., `kolagenas-raukslems.md` → `/mitai/kolagenas-raukslems/`. Pavadinime naudokite tik mažąsias raides be lietuviškų ženklų ir brūkšnelius.

## Failo struktūra

Viršuje, tarp `---` eilučių, yra laukai. Žemiau jų rašomas tekstas.

| Laukas | Ką rašyti |
|---|---|
| `teiginys` | Teiginys taip, kaip jį sako influenceriai, **be vardų** |
| `verdiktas` | `patvirtinta`, `is-dalies`, `nepatvirtinta`, `mitas` arba `pavojinga` |
| `irodymu_lygis` | `A`, `B`, `C` arba `D` (žr. svetainės puslapį „Kaip vertiname“) |
| `trumpai` | 1–2 sakiniai: išvada paprastai |
| `tema` | Pvz., `Papildai`, `Mityba`, `Sportas`, `Oda`, `Miegas`, `Psichika`, `Vaipas ir rūkymas` |
| `zymos` | Raktažodžiai paieškai |
| `raudonos_veliaveles` | Kaip atpažinti tokį melą |
| `ka_aptarti_su_gydytoju` | Bendri klausimai gydytojui, **be asmeninių patarimų** |
| `jautri_tema` | `true`, jei tema apie valgymo sutrikimus, savižudybę, narkotikus ir pan. Tada rodomi pagalbos telefonai |
| `saltiniai` | Tyrimai: pavadinimas, autoriai, metai, leidinys, `pmid` ir (arba) `doi`, `tipas`, `patikrinta` |
| `gydytojo_perziura.busena` | `laukia` → tik po dokumentuotos recenzijos `patvirtinta` (plius `data`) |
| `sukurta`, `atnaujinta` | Datos formatu `2026-11-30` |

Teksto skyriai: **Ką rodo tyrimai**, (jei reikia) **Kodėl tai pavojinga** / **Kodėl atrodo, kad veikia**, **Išvada**.

## Kaip peržiūrėti svetainę savo kompiuteryje

```bash
npm install
```

```bash
npm run dev
```

Atidarykite naršyklėje adresą, kurį parodys komanda (paprastai http://localhost:4321/sveikatos-mitai/).

## Redakcinės būsenos ir pataisymų istorija

Kiekvienas esamas straipsnis turi įrašą `src/data/redakcijos-registras.json`. Pridėjus naują mitą, į registrą būtina įtraukti jo failo ID ir pradinę audito būseną `pilnas-auditas-laukia`. Reikšmingus jau publikuoto straipsnio pakeitimus įrašykite į `src/data/pataisymai.json` tame pačiame pakeitime. Registrų nuoseklumą automatiškai tikrina `scripts/check_editorial_register.py` ir GitHub Actions.

Būsenos `redakciskai-patikslinta` negalima naudoti kaip pilno audito ar gydytojo patvirtinimo. Gydytojo peržiūra valdoma atskirai kiekvieno straipsnio `gydytojo_perziura` lauke.
