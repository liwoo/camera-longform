import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import path from 'path'; import fs from 'fs';
const times = process.argv.slice(3).map(Number); const outDir = process.argv[2];
fs.mkdirSync(outDir, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const comp = await selectComposition({serveUrl, id: process.env.COMP || 'LF3'});
for (const t of times) {
  await renderStill({serveUrl, composition: comp, frame: Math.min(comp.durationInFrames - 1, Math.round(t * 24)), output: `${outDir}/t${String(t.toFixed(1)).padStart(6, '0')}.jpg`, imageFormat: 'jpeg', jpegQuality: 80});
  process.stdout.write('.');
}
console.log('done');
