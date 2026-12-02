import { mkdtemp, copyFile, writeFile, unlink, rmdir } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const mobile = fileURLToPath(new URL('./', import.meta.url));
const staging = await mkdtemp(join(mobile, '.adet-check-'));
const files = [];
async function stage(source, name) {
  const output = join(staging, name);
  await copyFile(new URL(source, import.meta.url), output);
  files.push(output);
}
try {
  for (const number of [...Array.from({length:19},(_,i)=>i+1),21]) {
    const id = String(number).padStart(2, '0');
    await stage('../M' + id + '/App.tsx', 'M' + id + '.tsx');
  }
  await stage('../M12/CameraExtension.tsx', 'camera-extension.tsx');
  const config = join(staging, 'tsconfig.json');
  await writeFile(config, JSON.stringify({extends:'../tsconfig.json',include:['*.tsx']}));
  files.push(config);
  const result = spawnSync(process.execPath, [fileURLToPath(new URL('../../offline-lab/starter/node_modules/typescript/bin/tsc', import.meta.url)),'--noEmit','-p',config], {stdio:'inherit'});
  process.exitCode = result.status ?? 1;
  if (!process.exitCode) console.log('Checked current M01-M19/M21 core checkpoints and the M12 camera extension. The separate M05 Router project has its own configuration.');
} finally {
  for (const file of files) await unlink(file);
  await rmdir(staging);
}
