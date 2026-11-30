// Copies three.js and the fonts from node_modules into www/, so the game runs with no internet (inside the app and on the web).
import { cpSync, mkdirSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
const nm = 'node_modules', www = 'www';
const need = p => { if (!existsSync(p)) { console.error(`missing ${p} — run "npm install" first`); process.exit(1); } return p; };

// three.js r170: the core build plus only the addons the game imports (and what they import)
const three = need(join(nm, 'three'));
mkdirSync(join(www, 'vendor/three/build'), { recursive: true });
for (const f of readdirSync(join(three, 'build'))) if (f.endsWith('.module.js') || f === 'three.core.js') cpSync(join(three, 'build', f), join(www, 'vendor/three/build', f));
for (const dir of ['environments', 'geometries', 'postprocessing', 'shaders'])
  cpSync(join(three, 'examples/jsm', dir), join(www, 'vendor/three/examples/jsm', dir), { recursive: true });

// fonts: Anton 400 and Rubik 500/700/900 (Rubik includes the Hebrew subset)
const fonts = { anton: ['400'], rubik: ['500', '700', '900'] };
for (const [fam, weights] of Object.entries(fonts)) {
  const src = need(join(nm, '@fontsource', fam)), dst = join(www, 'fonts', fam);
  mkdirSync(join(dst, 'files'), { recursive: true });
  for (const w of weights) cpSync(join(src, `${w}.css`), join(dst, `${w}.css`));
  for (const f of readdirSync(join(src, 'files'))) if (weights.some(w => f.includes(`-${w}-normal.`))) cpSync(join(src, 'files', f), join(dst, 'files', f));
}
console.log('vendor: three.js and fonts copied into www/');
