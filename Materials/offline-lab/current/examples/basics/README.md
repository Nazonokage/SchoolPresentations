# Current EDP basics example pack

All lab PCs already have Node.js. M01–M05 use the plain JavaScript files in ../prelims. Run those files using node. M06–M08 use TypeScript; prepare its packages separately. M09 onward uses browser HTML except the M17 timer and M19 console examples.

## TypeScript setup for M06–M08

Open a terminal in this folder. Run `npm install` once, keep the resulting package-lock.json and use `npm ci` for later reproducible installation. These project dependencies pin the compiler to 5.9.3 and Node typings to 24.10.0; they are a course baseline, not a newest-version claim. Initial installation needs internet or a prepared cache.

Run `npm run check`, then `npm run build`. After a successful build, run `node dist/m06.js`, `node dist/m07.js` or `node dist/m08.js`. If PowerShell blocks npm.ps1 use npm.cmd. The compiled files supplied in dist are convenient runnable copies; still check changed TypeScript sources before running rebuilt output.

For a quick runner, optionally install tsx with `npm install -D tsx`, then use `npx tsx m06.ts`. tsx execution does not perform a full type check. See ../../modules/TYPESCRIPT_STARTER_GUIDE.md for the detailed practice guide and toggleTask challenge.

## Browser examples

Open m09.html through m16.html, m18.html, m20.html or m21.html directly in a browser. Keep each JavaScript companion beside its HTML. These pages need no server, database, broker or network API. M20 and M21 reuse the small M18 starter for explanation and project preparation.

Run `node m17.js` for the timer trace and `node m19.js` for review. Browser files use document and must be opened through their HTML rather than executed as console programs.

## Expected limits

All application state is in memory and resets on reload. These are small teaching examples, not persistent or multi-user services. Advanced examples elsewhere in the old pack are historical references and are not required by the current module sequence.
