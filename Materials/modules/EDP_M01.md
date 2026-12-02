# EDP Module 01: Running JavaScript, Variables and Data Types

[Module index](README.md) · [Prelim setup](../examples/prelims/README.md)

**Period:** Prelim · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

This lesson builds the JavaScript skills needed before writing event-driven interfaces. Work through one small program, predict its output, then change it independently.

### Learning targets

1. Run a small program in the browser console and from a saved file.
2. Compare var, let and const, choose an appropriate declaration, and identify the type of a value.
3. Distinguish numeric values from text before performing a calculation.

**Prerequisites:** No JavaScript experience required. Node.js is already installed on all computer-lab PCs; a browser provides the console and HTML preview route.

**Suggested pacing:** 5 minutes recap, 25 minutes explanation and tracing, 15 minutes guided practice, 10 minutes assessment and 5 minutes feedback. Coding meetings may use 15 minutes explanation and 30 minutes coding instead. Add guided practice and feedback for a 90-minute meeting. M05 may use the extra time for its optional DOM preview.

## B. Main lesson

### Running the first program

Open a browser, open Developer Tools and choose Console. Type `console.log("Hello, JavaScript!");` and press Enter. The browser prints the message. The console may also display `undefined` as the result of the logging call; that is separate from the printed message.

For a saved browser program, create `index.html` and `app.js` in the same folder. Link them with `<script src="app.js" defer></script>` in the HTML head. Open the HTML in a browser, then open its console. Save edits and reload the page. `defer` makes this external script run after HTML parsing, so it can later select page elements.

For a console program with Node already installed, open a terminal in the code folder and run `node m01.js`. Node runs JavaScript without a webpage. Browser DOM names such as `document` are unavailable in a normal Node program. No npm installation is needed for these Prelim examples.

### Statements, variables and comments

A statement performs an action. Identifiers are case-sensitive: `price` and `Price` are different names. `//` begins a line comment. Use `const` when you will not reassign the binding, and `let` when its value changes. A `const` declaration needs an initial value. Recognize `var` in older examples, but use `let` and `const` in these lessons.

### var, let and const

| Feature | var | let | const |
| --- | --- | --- | --- |
| Reassign the binding | Yes | Yes | No |
| Redeclare in the same scope | Repeated var declarations are allowed, subject to conflicts with lexical declarations | No | No |
| Scope | Enclosing function, or the relevant top-level environment | Enclosing block | Enclosing block |
| Read before declaration | Usually undefined before the assignment executes | ReferenceError in the temporal dead zone | ReferenceError in the temporal dead zone |
| Initializer required in an ordinary declaration | No | No | Yes |
| Use in this course | Recognize older code | Values that will change | Default when reassignment is unnecessary |

Scope means where a name is available. Braces form a block for let and const. A var declaration inside an if block still belongs to its enclosing function. Module 4 gives functions and scope a full lesson. Top-level behavior also depends on whether code is a script or a module; avoid treating every top-level variable as a window property.

**Hoisting** describes declaration setup before execution reaches the written declaration. A var binding starts as undefined, while its assignment stays where it appears. Let and const bindings remain uninitialized until execution reaches their declaration. This earlier region is the **temporal dead zone**. Do not teach let and const as simply "not hoisted." Declare names before using them in normal student code.

**Const protects the binding.** It does not freeze an array or object. Later, `const student = { name: "Alex" }; student.name = "Sam";` is allowed because the variable still refers to the same object. `student = { name: "Sam" };` tries to replace the binding and throws. Module 5 revisits this with order items.

```javascript
var oldScore = 1;
var oldScore = 2; // Same-scope var redeclaration is allowed here.
let score = 1;
score = 2;       // Reassignment is allowed.
const passingScore = 75;
// passingScore = 80; // Would throw on reassignment.
console.log(oldScore, score, passingScore); // 2 2 75
```

These snippets are demonstrations, not extra graded work. A short companion file, [declarations.js](../examples/prelims/declarations.js), safely demonstrates the scope and pre-declaration behavior after the main lesson. It labels and catches the expected errors. Use it again in Module 4.

### Data types

| Type | Example | Meaning |
| --- | --- | --- |
| string | `"Mika"` | Text, including text made of digits |
| number | `25`, `2.5` | Ordinary integer and decimal values |
| boolean | `true`, `false` | A logical value |
| undefined | `let result;` | No assigned value yet |
| null | `const selection = null;` | An intentional empty value |
| bigint | `123n` | Integer values using BigInt syntax; recognition only |
| symbol | `Symbol("id")` | A unique primitive value; recognition only |
| object | `{ name: "Mika" }` | Related properties; arrays are also objects |

The first seven are primitive types. Use `typeof` to inspect values, but remember the historical result `typeof null === "object"`. Arrays also produce `"object"`; Module 5 introduces `Array.isArray`. A function gives `"function"` with `typeof`.

### Converting text to numbers

`"25"` is a string and `25` is a number. `Number("25")` produces a number. `Number("hello")` produces `NaN`, a numeric value representing a failed conversion. `Number.isNaN(value)` detects NaN. An empty string converts to zero, so a future form must check blank input separately. Module 2 explains why `"25" + 5` produces text.

## C. Guided program

[Open m01.js](../examples/prelims/m01.js). From `EDP/examples/prelims`, run `node m01.js`, or paste the code into a fresh browser console. Repeated const declarations in the same console may cause a redeclaration error; reload the page or use a fresh context.

```javascript
const student = "Mika";
let budget = 100;
budget = 80;
const priceText = "25";
const price = Number(priceText);
let result;
const selection = null;
console.log(student, budget);
console.log(typeof priceText, typeof price);
console.log(typeof result, selection === null);
console.log(Number.isNaN(Number("hello")));
```

Expected console output:

```text
Mika 80
string number
undefined true
true
```

### Common mistake and repair

`const budget = 100; budget = 80;` throws a TypeError on reassignment. Use `let` when reassignment is part of the program. A misspelled identifier can cause a ReferenceError. Read the message and line number before changing code.

### Guided practice

Create name, age and enrolled variables using sensible types. Convert the text "50" into a number. Predict each typeof result before running the file.

### Connection to event-driven programming

A later input event will supply a string from an HTML input. These type and conversion skills will make its handler produce the correct result.

## D. Assessment and wrap-up

### 10-item quiz

1. Which tool runs JavaScript directly inside a browser?
2. Which declaration suits a running total that changes?
3. Are "25" and 25 the same type?
4. What does typeof true return?
5. What does typeof an unassigned let variable return?
6. What does Number("12") + 3 produce?
7. Why does reassigning a const binding fail?
8. Why is typeof null a misleading test for a plain object?
9. Which command runs m01.js with Node?
10. How would you check whether Number("oops") failed?

Guided practice is ungraded. Submit only the assigned quiz or coding activity. Summative and periodical exams have separate slots. Explain one line that changes a value and predict one different input before leaving.

## Sources

[Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [Types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Data_structures) · [Var](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var) · [Let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let) · [Const](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)
