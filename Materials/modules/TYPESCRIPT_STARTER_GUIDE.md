# TypeScript starter guide after JavaScript Prelims

[Module index](README.md) · [Runnable starter](../examples/ts-basics/index.ts)

Use this guide alongside M06–M08, after the five JavaScript fundamentals lessons and before the DOM/event unit. It is available as reference during Prelims, but is not part of the Prelim assessment.

All computer-lab PCs already have Node.js installed. Students can immediately run the plain JavaScript lessons with `node`. TypeScript adds static type checking to JavaScript. For this guide, install a compiler and practice runner in the practice folder. Node being installed does not guarantee those npm packages are installed.

## 1. Prepare the folder

In a terminal, check the installed tools:

```powershell
node --version
npm --version
```

For a new practice folder, run these commands on separate lines:

```powershell
mkdir ts-basics
cd ts-basics
npm init -y
npm install -D typescript tsx @types/node
```

Internet or an instructor-prepared npm cache is needed for the initial installation. Keep package.json and package-lock.json so the instructor can reproduce the same dependencies with `npm ci`. Record the installed Node and package versions when preparing the lab. If PowerShell blocks npm.ps1, use `npm.cmd` and `npx.cmd`, or open Command Prompt; there is no need to change the PC execution policy for this exercise.

| Package | Purpose |
| --- | --- |
| typescript | Supplies tsc for checking types and compiling to JavaScript |
| tsx | Runs a TypeScript file for quick practice without a separate manual build |
| @types/node | Supplies type declarations for Node APIs; it does not install Node |

If using the supplied `examples/ts-basics` starter, open a terminal in that folder and run `npm init -y` and the install command there. It already includes index.ts and tsconfig.json. Keep them together.

## 2. Use a small explicit configuration

For a new folder, create tsconfig.json with the following contents. An alternative is `npx tsc --init`, but that generated configuration can differ by compiler version. Use the explicit file below for this lesson, and do not run init over the supplied starter configuration.

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "types": ["node"],
    "outDir": "dist",
    "noEmitOnError": true,
    "skipLibCheck": true
  },
  "include": ["index.ts"]
}
```

`strict` enables stricter checking, including null-related checks. `outDir` separates generated files from the source. `noEmitOnError` prevents a failed build from writing new JavaScript. The compiler does not automatically delete old output after a later failure, so run the generated file only after a successful build. `NodeNext` follows Node's module rules. This first exercise uses no imports.

## 3. Learn the basic types

Create index.ts, or open the supplied starter. Add the following pieces to the same file. You will run the completed program in section 7.

### Type inference and annotations

```typescript
let learnerName: string = "Alex";
let lessonsCompleted = 1; // Inferred as number.
let isReady: boolean = true;
```

The colon introduces a type annotation. Inference lets TypeScript discover a type from an initial value. Assigning `"two"` to lessonsCompleted would be a type error. Use lowercase `string`, `number` and `boolean` for these primitive types.

### Arrays and tuples

```typescript
const topics: string[] = ["Types", "Interfaces", "Functions"];
const scorePair: [string, number] = ["Quiz 1", 95];
```

The array holds strings. The tuple describes the expected type and position of each entry. Tuples provide compile-time structure; they do not become a different kind of frozen runtime array. Review the Prelim rule that const does not freeze an array.

### Object shapes with interface or type

```typescript
interface Task {
  id: number;
  title: string;
  done?: boolean;
}

const firstTask: Task = {
  id: 1,
  title: "Run first TypeScript file"
};
```

The question mark makes done optional. Reading it may produce undefined. An interface describes the object's expected properties. A type alias can describe this shape too: `type Task = { id: number; title: string; done?: boolean };`. Choose one Task declaration in your file rather than pasting both alternatives with the same name.

### Typed functions and return values

```typescript
function formatTask(task: Task): string {
  const status = task.done ? "DONE" : "TODO";
  return `[${status}] ${task.title}`;
}
```

The function accepts a Task and returns a string. An omitted done value follows the TODO branch. TypeScript helps check the agreed shape; it does not inspect external data automatically.

### Union types and narrowing

```typescript
function printId(id: string | number): void {
  if (typeof id === "string") {
    console.log(id.toUpperCase());
  } else {
    console.log(id.toFixed(0));
  }
}
```

The union allows either a string or a number. The typeof condition narrows the type in each branch. The function prints a result rather than returning a useful value, so the return annotation is void. Type annotations disappear from emitted JavaScript; the typeof condition stays because it is runtime code.

## 4. Add calls and inspect the output

Append these statements after the definitions:

```typescript
console.log(learnerName, lessonsCompleted, isReady);
console.log(topics.join(", "));
console.log(scorePair[0], scorePair[1]);
console.log(formatTask(firstTask));
printId("task-1");
printId(42);
```

Expected output:

```text
Alex 1 true
Types, Interfaces, Functions
Quiz 1 95
[TODO] Run first TypeScript file
TASK-1
42
```

## 5. Understand checking, running and compiling

| Command | What it does |
| --- | --- |
| npx tsc --noEmit | Checks the configured project without writing generated JavaScript |
| npx tsx index.ts | Transforms and runs the file for practice; it does not perform full type checking |
| npx tsc | Checks the configured project and, on success, emits JavaScript under dist |
| node dist/index.js | Executes the emitted JavaScript using Node |

Run project commands from the folder containing tsconfig.json. Use `npx tsc --noEmit` rather than `npx tsc index.ts --noEmit` when you want the project configuration to apply; supplying input filenames directly changes how tsc uses configuration.

Some Node versions can execute a subset of TypeScript syntax directly. This guide uses tsx or a compiler step so the lesson does not depend on that version-specific feature. Executing TypeScript directly is still separate from checking its types.

## 6. Practice challenge

Add `toggleTask(task: Task): Task`. It should return a new task with done flipped while leaving the supplied object unchanged. Treat an omitted done value as false.

Check three behaviors: the first toggle yields done true, the second toggle yields done false, and the original task remains unchanged. Log the formatted original and toggled values. Predict the results before running them. The instructor reference uses object spread to make a shallow copy; no nested data is involved here.

Try a deliberate mistake such as `lessonsCompleted = "two";`, run the type check and read the error. Then repair it. Do not leave the mistake in the final source. A tsx execution that happens to complete is not evidence that the type check passed.

## 7. Run the completed program

First check types:

```powershell
npx tsc --noEmit
```

After a successful check, use the quick practice route:

```powershell
npx tsx index.ts
```

Or build, confirm success, then execute the generated file:

```powershell
npx tsc
node dist/index.js
```

## 8. Connection to HTML event listeners

The Node practice file has no document or HTML elements. In the later browser unit, compile TypeScript to JavaScript and link the emitted .js file in HTML. Ordinary script tags do not understand `: number` or interface declarations. That browser project needs DOM typings and an appropriate browser configuration rather than blindly reusing this Node-focused setup.

A typed listener still uses the same Prelim skills: a function receives input, a condition checks it, an array or object stores state, and the handler updates the page. Teach DOM selection and null checks before adding types to an event handler. User input still needs runtime validation even when the handler has TypeScript annotations.

## References

[TypeScript for JavaScript programmers](https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html) · [Everyday types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) · [Compiler commands](https://www.typescriptlang.org/docs/handbook/compiler-options.html) · [tsx project](https://github.com/privatenumber/tsx)
