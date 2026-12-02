# EDP Module 06: Getting Started with TypeScript

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M06.html)

**Period:** Midterm · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

Set up TypeScript using the installed Node.js runtime. Understand the compiler, tsx, tsconfig.json, and the difference between checking, running and compiling.

### Learning targets

1. Explain javascript first using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### JavaScript first

Start with a function you already understand. TypeScript adds a way to describe its expected inputs and output. The calculation still uses ordinary JavaScript operators.

### The practice folder

Node.js is installed on all lab PCs. In a new folder run npm init -y, then npm install -D typescript tsx @types/node. Initial installation needs internet or a prepared cache. Keep the lockfile for reproducible setup.

### Checking and running

Run npx tsc --noEmit to check the configured project. Run npx tsx m06.ts for quick practice. tsx transforms and runs code without full type checking. Run npx tsc to emit JavaScript and node dist/m06.js to execute it.

### The project configuration

Use the supplied tsconfig.json with strict enabled and a dist output folder. Run commands in the project folder without adding input filenames to the tsc project command. A successful run does not prove the types are correct.

## C. Guided program

From examples/basics, run `npm run check`, then `npm run build`, then `node dist/m06.js`. After installing tsx, `npx tsx m06.ts` is the quick execution route; it does not replace the check.

[Complete source](../examples/basics/m06.ts)

```typescript
function total6(price: number, quantity: number): number {
  return price * quantity;
}
console.log("Total:", total6(25, 3));
```

### Expected behavior

```text
Total: 75
```

### Common mistake and repair

Typing annotations into a .js file or an ordinary HTML script causes syntax problems. Keep TypeScript in .ts source files and load emitted .js files in HTML.

### Guided practice

Set up the practice folder, check this file, run it, and compile it. Independently add a typed calculateChange function. Introduce one wrong argument type, observe the checker message, then repair it.

## D. Assessment and wrap-up

### Coding activity

Set up the practice folder, check this file, run it, and compile it. Independently add a typed calculateChange function. Introduce one wrong argument type, observe the checker message, then repair it.

Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
