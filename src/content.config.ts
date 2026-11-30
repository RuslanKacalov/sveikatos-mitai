import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// Kiekvienas mitas yra atskiras failas src/content/mitai/<pavadinimas>.md
// Laukų aprašymas: docs/kaip-prideti-mita.md
const saltinis = z.object({
  pavadinimas: z.string(),
  autoriai: z.string(),
  metai: z.number(),
  leidinys: z.string(),
  pmid: z.string().optional(),
  doi: z.string().optional(),
  url: z.string().url().optional(),
  tipas: z.enum([
    'sistemine-apzvalga',
    'metaanalize',
    'rct',
    'stebejimo',
    'apzvalga',
    'gyvunai',
    'in-vitro',
    'gaires',
    'institucija',
    'kita',
  ]),
  // true tik tada, kai PMID / DOI ranka arba automatiškai patikrintas PubMed / Crossref
  patikrinta: z.boolean(),
});

const mitai = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/mitai' }),
  schema: z.object({
    teiginys: z.string(),
    verdiktas: z.enum(['patvirtinta', 'is-dalies', 'nepatvirtinta', 'mitas', 'pavojinga']),
    irodymu_lygis: z.enum(['A', 'B', 'C', 'D']),
    trumpai: z.string(),
    tema: z.string(),
    zymos: z.array(z.string()).default([]),
    raudonos_veliaveles: z.array(z.string()).default([]),
    ka_aptarti_su_gydytoju: z.array(z.string()).default([]),
    jautri_tema: z.boolean().default(false),
    saltiniai: z.array(saltinis).min(1),
    gydytojo_perziura: z.object({
      busena: z.enum(['laukia', 'patvirtinta', 'reikia-taisyti']),
      data: z.string().optional(),
    }),
    sukurta: z.string(),
    atnaujinta: z.string(),
    paruose: z.string().default('Paruošta su DI pagalba'),
  }),
});

export const collections = { mitai };
