import { defineConfig } from 'astro/config';

// Svetainė talpinama GitHub Pages adresu https://ruslankacalov.github.io/sveikatos-mitai/
// Jei vėliau bus savas domenas (pvz., sveikatosmitai.lt), pakeiskite `site` ir nustatykite `base: '/'`.
export default defineConfig({
  site: 'https://ruslankacalov.github.io',
  base: '/sveikatos-mitai',
  trailingSlash: 'ignore',
});
