// Bendros etiketės, naudojamos visoje svetainėje.

export const VERDIKTAI = {
  patvirtinta: { pavadinimas: 'Patvirtinta', aprasymas: 'Kokybiški tyrimai teiginį patvirtina.', klase: 'v-patvirtinta' },
  'is-dalies': { pavadinimas: 'Iš dalies teisinga', aprasymas: 'Dalis teiginio pasitvirtina, bet jis perdėtas arba galioja ne visiems.', klase: 'v-is-dalies' },
  nepatvirtinta: { pavadinimas: 'Nepatvirtinta', aprasymas: 'Kokybiškų tyrimų su žmonėmis trūksta. Tai nereiškia, kad teiginys melagingas, bet ir neįrodyta, kad tiesa.', klase: 'v-nepatvirtinta' },
  mitas: { pavadinimas: 'Mitas', aprasymas: 'Tyrimai teiginiui prieštarauja.', klase: 'v-mitas' },
  pavojinga: { pavadinimas: 'Pavojinga', aprasymas: 'Pasielgus pagal teiginį galima rimtai pakenkti sveikatai, pvz., atsisakius veiksmingo gydymo.', klase: 'v-pavojinga' },
} as const;

export const LYGIAI = {
  A: { pavadinimas: 'A: stiprūs įrodymai', aprasymas: 'Daug kokybiškų tyrimų su žmonėmis, rezultatai sutampa (sisteminės apžvalgos, didelės atsitiktinių imčių studijos).' },
  B: { pavadinimas: 'B: vidutiniai įrodymai', aprasymas: 'Keli tyrimai su žmonėmis, bet yra apribojimų (pavienės atsitiktinių imčių studijos, didelės stebėjimo studijos).' },
  C: { pavadinimas: 'C: silpni įrodymai', aprasymas: 'Maži, trumpi ar prastos kokybės tyrimai su žmonėmis.' },
  D: { pavadinimas: 'D: įrodymų žmonėms nėra', aprasymas: 'Tik laboratoriniai ar gyvūnų tyrimai, teorijos ar nuomonės.' },
} as const;

export const SALTINIO_TIPAI: Record<string, string> = {
  'sistemine-apzvalga': 'Sisteminė apžvalga',
  metaanalize: 'Metaanalizė',
  rct: 'Atsitiktinių imčių klinikinis tyrimas',
  stebejimo: 'Stebėjimo tyrimas',
  apzvalga: 'Apžvalginis straipsnis',
  gyvunai: '🐭 Tik gyvūnų tyrimas',
  'in-vitro': '🧫 Tik ląstelių (in vitro) tyrimas',
  gaires: 'Klinikinės gairės',
  institucija: 'Sveikatos institucijos informacija',
  kita: 'Kita',
};

export const PERZIURA = {
  laukia: 'Laukia gydytojo peržiūros',
  patvirtinta: 'Patikrinta gydytojo',
  'reikia-taisyti': 'Taisoma po gydytojo pastabų',
} as const;

export function nuoroda(kelias: string): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  return `${base}/${kelias.replace(/^\//, '')}`;
}
