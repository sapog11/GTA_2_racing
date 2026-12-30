// Copies ../public into ./www for the native app.
// Music (~140 MB), promo videos and radio clip pictures (~47 MB) stream from the web host at runtime,
// dev folders are left out. Google Play accepts at most 200 MB for the base module.
import { cpSync, rmSync, mkdirSync, writeFileSync } from 'node:fs';
import { join, relative, sep } from 'node:path';

const SRC = new URL('../public', import.meta.url).pathname;
const OUT = new URL('./www', import.meta.url).pathname;
const SKIP = ['music', 'ref', 'tools'];

rmSync(OUT, { recursive: true, force: true });
cpSync(SRC, OUT, {
  recursive: true,
  filter: (p) => {
    const r = relative(SRC, p);
    if (!r) return true;
    const u = r.split(sep).join('/');
    if (u === 'art/story' || /^promo\/.*\.mp4$/.test(u)) return false;
    const top = r.split(sep)[0];
    return !SKIP.includes(top) && !top.startsWith('.');
  },
});

// Firebase config for online mode (fetched at build time, not committed)
try {
  const res = await fetch('https://gta-2-racing.web.app/__/firebase/init.json');
  if (res.ok) {
    mkdirSync(join(OUT, '__/firebase'), { recursive: true });
    writeFileSync(join(OUT, '__/firebase/init.json'), await res.text());
  }
} catch (e) {
  console.warn('firebase init.json not fetched:', e.message);
}
console.log('www ready');
