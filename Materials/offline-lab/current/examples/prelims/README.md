# JavaScript Prelim examples

Start here for the revised M01–M05. These examples use plain JavaScript and require no npm packages or TypeScript compiler.

All computer-lab PCs already have Node.js installed. The main lab workflow is `node m01.js`, then the next lesson file. Use the browser for the DOM preview.

## Browser route

Open index.html in a browser and open Developer Tools, then Console. Edit app.js, save and reload. Paste an individual m01.js–m05.js program into a fresh console to run that lesson. index.html intentionally loads app.js only; it does not execute all five files together.

## Node route

With Node installed, open a terminal in this folder and run `node m01.js`, changing the two-digit number for each lesson. Node is optional for Prelims. The DOM preview belongs in a browser, where document exists.

## Lesson files

| File | Focus |
| --- | --- |
| m01.js | Running code, variables, types and conversion |
| m02.js | Arithmetic, assignment, comparison and logical operators |
| m03.js | Conditions, switch and loops |
| m04.js | Functions, returns, callback references and scope |
| m05.js | Arrays, objects and a reusable total function |
| event-preview.html and event-preview.js | Optional button/listener connection after Module 5 |

For the preview, open event-preview.html directly. Click Show order total. The first click displays `Total: ₱65. Clicks: 1`; the second displays `Total: ₱65. Clicks: 2`. The console also logs `click show-order`. No network request, package installation or server is needed.

TypeScript and the deeper event-driven examples are later coursework. The older m01.mjs–m05.mjs examples one folder above belong to the previous advanced Prelim sequence.

## Declaration comparison

Run `node declarations.js` for var/let/const reassignment, function versus block scope, hoisting, temporal dead zones and const object mutation. Expected ReferenceError and TypeError cases are caught and labelled. Revisit the function examples during Module 4.

[TypeScript starter guide after Prelims](../../modules/TYPESCRIPT_STARTER_GUIDE.md)
