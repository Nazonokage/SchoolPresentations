"""Author the requested JavaScript fundamentals revision; preserve earlier material."""
from pathlib import Path
import re
import json

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / 'research/archive/prelims-before-2026-11-24'
ARCHIVE.mkdir(parents=True, exist_ok=True)
for rel in ['README.md', 'EDP_compiled contents.md', 'modules/README.md',
            'modules/QUICK_REFERENCE.md', 'instructor/TEACHING_GUIDE.md',
            'instructor/ANSWER_KEY.md', 'instructor/COVERAGE_MAP.md'] + [f'modules/EDP_M{i:02}.md' for i in range(1, 6)]:
    dst = ARCHIVE / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        dst.write_bytes((ROOT / rel).read_bytes())

def write(rel, content):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.strip() + '\n', encoding='utf-8')

SOURCES = {
    'guide': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide',
    'types': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Data_structures',
    'operators': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_operators',
    'control': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling',
    'loops': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration',
    'functions': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions',
    'arrays': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array',
    'objects': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects',
    'dom': 'https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction',
    'listener': 'https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener',
    'event': 'https://developer.mozilla.org/en-US/docs/Web/API/Event',
    'loop': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model',
    'ts': 'https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html',
    'var': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var',
    'let': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let',
    'const': 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const',
}

GLOSSARY = '''
| Term | Beginner explanation | Example or detail |
| --- | --- | --- |
| Event | A signal dispatched when something happens | `click`, `load`, `keydown` |
| Event listener | A function registered to run when a specific event occurs | `button.addEventListener("click", showMessage)` |
| Event object | An object carrying details about the occurrence | `event.target`, `event.currentTarget`, `event.key` on keyboard events, `event.clientX` on mouse events |
| Event loop | The host coordinates queued work so an eligible callback can run after current synchronous work finishes | A click handler waits while the current code is running. Microtasks also affect scheduling. |

`target` identifies the element where an event originated, while `currentTarget` identifies the element whose listener is currently executing. Available properties depend on the event type. A keyboard event has `key`; a basic `Event` does not promise mouse coordinates.

JavaScript supports event-driven programs. Ordinary JavaScript statements still execute in sequence, and browser APIs supply DOM events and scheduling. Registering a listener does not immediately call it. A handler runs its synchronous code to completion before another queued task runs.

The event-loop description is a beginner model. Detailed tasks, microtasks and timer ordering belong to the later event-driven unit. Events can also be dispatched synchronously by code, so every event does not necessarily wait in a task queue.
'''

lessons = [
dict(n=1, title='Running JavaScript, Variables and Data Types',
targets=['Run a small program in the browser console and from a saved file.', 'Choose let or const and identify the type of a value.', 'Distinguish numeric values from text before performing a calculation.'],
sections='''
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
''',
code='''const student = "Mika";
let budget = 100;
budget = 80;
const priceText = "25";
const price = Number(priceText);
let result;
const selection = null;
console.log(student, budget);
console.log(typeof priceText, typeof price);
console.log(typeof result, selection === null);
console.log(Number.isNaN(Number("hello")));''',
output='Mika 80\nstring number\nundefined true\ntrue',
failure='`const budget = 100; budget = 80;` throws a TypeError on reassignment. Use `let` when reassignment is part of the program. A misspelled identifier can cause a ReferenceError. Read the message and line number before changing code.',
practice='Create name, age and enrolled variables using sensible types. Convert the text "50" into a number. Predict each typeof result before running the file.',
connection='A later input event will supply a string from an HTML input. These type and conversion skills will make its handler produce the correct result.',
questions=[('Which tool runs JavaScript directly inside a browser?', 'The Developer Tools Console.'), ('Which declaration suits a running total that changes?', 'let.'), ('Are "25" and 25 the same type?', 'No. They are string and number.'), ('What does typeof true return?', '"boolean".'), ('What does typeof an unassigned let variable return?', '"undefined".'), ('What does Number("12") + 3 produce?', '15.'), ('Why does reassigning a const binding fail?', 'const prevents reassignment of that binding.'), ('Why is typeof null a misleading test for a plain object?', 'It returns "object" because of a historical language behavior; check null explicitly.'), ('Which command runs m01.js with Node?', 'node m01.js.'), ('How would you check whether Number("oops") failed?', 'Number.isNaN(Number("oops")) returns true.')],
sources=['guide','types','var','let','const']),
dict(n=2, title='Arithmetic and Other Operators',
targets=['Calculate results using arithmetic and assignment operators.', 'Compare values with strict equality and relational operators.', 'Combine Boolean conditions and explain simple type conversion.'],
sections='''
### Arithmetic and assignment

`+`, `-`, `*`, `/`, `%` and `**` perform addition, subtraction, multiplication, division, remainder and exponentiation. `7 / 2` gives `3.5`; JavaScript does not automatically use integer division. `7 % 2` gives `1`. Parentheses make the intended order clear: `(2 + 3) * 4` gives `20`, while `2 + 3 * 4` gives `14`.

`=` assigns. `+=`, `-=`, `*=`, `/=` and `%=` combine an operation with assignment. `count++` increases count by one and `count--` decreases it by one. Start with these as standalone statements; avoid embedding several increments inside one expression. Number arithmetic uses floating-point representation, so some decimals are approximate.

### Comparisons

`===` and `!==` compare without converting between different types. `==` and `!=` may convert operands, so the default in this course is strict equality. `5 === "5"` is false. `>`, `<`, `>=` and `<=` compare magnitude. A comparison returns a Boolean value; `=` does not ask a question.

### Logical operators and conditional expressions

For Boolean operands, `&&` means both conditions hold, `||` means at least one holds, and `!` negates a condition. These operators short-circuit. More generally, `&&` and `||` return an operand rather than always returning a Boolean. Begin with Boolean expressions such as `budget >= total && enrolled`.

Recognize common falsy values: `false`, `0`, `""`, `null`, `undefined` and `NaN`. The ternary operator `condition ? a : b` chooses an expression result. Module 3 develops larger decisions with if/else.

### Addition and conversion

`+` also concatenates text: `"25" + 5` gives `"255"`. Convert numeric text deliberately with `Number` before adding. Template literals use backticks: `` `Total: ${total}` `` inserts a value into text. Keep the numeric calculation separate from the display message.
''',
code='''const price = 25;
const quantity = 3;
const total = price * quantity;
let budget = 100;
budget -= total;
console.log(total, budget);
console.log(7 / 2, 7 % 2, 2 ** 3);
console.log(2 + 3 * 4, (2 + 3) * 4);
console.log(5 === "5", Number("5") === 5);
console.log(total <= 100 && quantity > 0);
console.log("25" + 5, Number("25") + 5);''',
output='75 25\n3.5 1 8\n14 20\nfalse true\ntrue\n255 30',
failure='A calculation that produces "255" instead of 30 probably used a string with +. Inspect typeof and convert the input. Division by zero produces Infinity for a nonzero finite numerator; later user-facing calculations should reject a zero divisor.',
practice='Predict 10 - 3 * 2, then change the grouping. Write a Boolean expression for a quantity greater than zero and a budget at least as large as the total.',
connection='A future Calculate button will call a function containing these same operators. First make the calculation correct without a button.',
task='Create a console canteen calculator using price, quantity and budget. Print the total, remaining budget and a Boolean showing affordability. Independently add a discount amount and recompute. Demonstrate both sufficient and insufficient budgets. Explain one string-concatenation bug and its repair.',
sources=['operators','types']),
dict(n=3, title='Control Structures and Loops',
targets=['Choose a branch with if/else or switch.', 'Trace for, while and for...of loops.', 'Repair an incorrect condition or a loop that fails to stop.'],
sections='''
### Conditional branches

`if (condition) { ... }` executes a block when its condition is truthy. `else if` checks another condition when the earlier one failed, and `else` handles the remaining case. Trace the conditions in order. Use braces consistently. A condition such as `score >= 75` compares, while `score = 75` assigns and can silently produce incorrect logic.

### Multiple named cases

`switch` selects a matching case using strict equality. Use `break` to leave the switch when fall-through is not intended, and `default` for an unmatched value. Prefer if/else for numeric ranges and switch for a few explicit values such as menu choices.

### Repeating a known number of times

`for (let i = 1; i <= 3; i++)` initializes a counter once, checks the condition before each iteration and updates the counter after the body. It visits 1, 2 and 3. Changing `<=` to `<` changes the boundary. `break` stops a loop; `continue` skips the rest of the current iteration.

### Repeating while a condition holds

`while` checks before the body and may run zero times. `do...while` checks after the body and therefore runs at least once. Ensure progress toward a false condition. A loop that never yields can freeze a browser page. It should never be used to wait for a click.

`for...of` visits the values of an iterable. A string works now, and Module 5 uses the same syntax for arrays. Do not confuse it with `for...in`, which enumerates property keys.
''',
code='''const budget = 50;
const total = 60;
if (budget >= total) {
  console.log("Order accepted");
} else {
  console.log("Need more budget");
}
const choice = "water";
switch (choice) {
  case "water": console.log("₱15"); break;
  case "juice": console.log("₱25"); break;
  default: console.log("Unavailable");
}
let sum = 0;
for (let i = 1; i <= 3; i++) { sum += i; }
console.log("Sum:", sum);
let remaining = 2;
while (remaining > 0) {
  console.log("Remaining:", remaining);
  remaining--;
}
for (const letter of "JS") { console.log(letter); }''',
output='Need more budget\n₱15\nSum: 6\nRemaining: 2\nRemaining: 1\nJ\nS',
failure='A while loop with no counter update may run forever. Stop execution, inspect initialization, condition and update, then use a small bounded example. A missing switch break can run the next case as well.',
practice='Change the budget to 100 and predict the selected branch. Change the for loop to sum 1 through 5. Add a new menu case and an unavailable-choice test.',
connection='A handler later uses if/else to validate input. Loops process existing data; listeners let the browser notify us about future interactions.',
questions=[('What does an else block represent?', 'The alternative when the preceding if/else-if conditions do not hold.'), ('Which structure suits a few named menu choices?', 'switch, although if/else is also valid.'), ('Can a while loop run zero times?', 'Yes, if its condition is false at the first check.'), ('What is the sum of 1, 2 and 3?', '6.'), ('How often does for (let i = 0; i < 3; i++) run?', 'Three times.'), ('What values does for...of visit in "JS"?', '"J", then "S".'), ('Why is if (score = 75) usually a bug?', 'It assigns instead of comparing.'), ('What can happen when a while counter never changes?', 'The loop may never terminate and can block the page.'), ('Which condition accepts scores of 75 and above?', 'score >= 75.'), ('Should a loop continuously wait for a button click?', 'No. Register a listener later; a busy loop blocks the page.')],
sources=['control','loops']),
dict(n=4, title='Functions, Parameters, Return Values and Scope',
targets=['Define and call a function with arguments.', 'Distinguish returning a value from printing one.', 'Explain block scope, outer state and a callback reference.'],
sections='''
### Defining and calling functions

A function groups instructions under a reusable name. Parameters are local names in the definition, and arguments are values supplied at the call. `function calculateTotal(price, quantity) { return price * quantity; }` defines the behavior. `calculateTotal(25, 3)` calls it and evaluates to 75.

### Return values and output

`return` ends the current function and supplies a value to the caller. `console.log` prints a value for observation. A function that reaches its end without returning a value yields undefined. Keep calculations reusable by returning their result, then decide how to display it at the call site. A default parameter such as `quantity = 1` applies when that argument is omitted or undefined.

### Function expressions and arrow functions

`const double = function (value) { return value * 2; };` stores a function in a variable. `const double = value => value * 2;` is a concise arrow function with an expression return. With a block body, write return explicitly when a result is needed. This lesson uses arrows for simple callbacks; detailed this binding is later reading.

### Scope

Scope determines where a name is available. `let` and `const` declared inside a block stay inside it. Function parameters and local variables belong to that function invocation. A function can read an outer variable through lexical scope. Give calculation functions explicit inputs so they are easier to explain and reuse. A const object may still have mutable properties, as Module 5 demonstrates.

### Callback references

A callback is a function supplied for another operation to call. `showMessage` refers to a function, while `showMessage()` calls it now. A callback does not automatically mean asynchronous work. Later, an event listener receives the function reference and calls it when the event occurs. For now, observe the distinction with a direct helper call.
''',
code='''function calculateTotal(price, quantity = 1) {
  return price * quantity;
}
const formatTotal = amount => `₱${amount}`;
console.log(formatTotal(calculateTotal(25, 3)));
console.log(calculateTotal(25));
const label = "Order";
function showMessage() { console.log(label); }
function runAction(action) { action(); }
runAction(showMessage);
let count = 0;
function increase() { count += 1; }
increase();
increase();
console.log("Count:", count);
if (true) {
  const localMessage = "Inside block";
  console.log(localMessage);
}''',
output='₱75\n25\nOrder\nCount: 2\nInside block',
failure='`const total = () => { 25 * 3; };` returns undefined because a block body needs return. Reading localMessage outside its block causes a ReferenceError. Passing showMessage() invokes the function immediately instead of passing its reference.',
practice='Write calculateChange(budget, total) with a returned result. Write an arrow formatter. Explain which count binding increase changes, and why localMessage is available only inside its block.',
connection='An event handler is a function. Its parameters can receive event details, and its scope can retain page state between clicks.',
task='Create calculateTotal(price, quantity) and calculateChange(budget, total), then call them with two different orders. Keep arithmetic in the functions and printing outside them. Independently add a default quantity. Demonstrate an insufficient-budget case and explain a missing-return bug. Finish by passing a named function to runAction without parentheses.',
sources=['functions']),
dict(n=5, title='Arrays and Objects with a DOM and Events Preview',
targets=['Read and update array items and object properties.', 'Combine a loop and a function to process an array of objects.', 'Recognize an HTML element, a DOM selection and a registered listener.'],
sections='''
### Arrays

An array stores an ordered collection. The first index is zero: `prices[0]` accesses the first value. `.length` counts items. `.push(value)` appends, `.pop()` removes the last item and `for...of` visits values. An out-of-range read yields undefined. Use `Array.isArray(value)` when checking for an array.

### Objects

An object groups named properties: `{ name: "Rice", price: 25 }`. Read `item.price` or `item["price"]`. Assign a new property value with `item.price = 30`. A const declaration prevents assigning an entirely different object to that binding, but it allows changing the existing object's properties.

An array of objects can represent several order items. A loop accumulates their cost using the same multiplication and assignment operators from Module 2. A function receives the array and returns a total. Optional reading: map builds an array of transformed values and filter builds an array containing matching items. Neither is required for the Prelim assessment.

### The DOM

HTML describes page structure, CSS controls appearance, and JavaScript changes behavior. The browser represents elements in the Document Object Model. `document.querySelector("#message")` finds the first matching element or returns null. `.textContent` reads or sets plain text. Use this for user-provided text rather than treating the text as HTML.

### A small event preview

After the array/object lesson, use the optional preview page linked below. A button click calls a registered function and updates a paragraph. The external script uses defer, so the elements exist before selection. `addEventListener("click", showOrder)` passes a reference. Writing showOrder() there would run it during setup.

This short preview connects the fundamentals to the subject. Deep event-loop traces, async code, Node emitters and TypeScript are later lessons. They are excluded from the Prelim quiz. The four event terms below are orientation vocabulary, not an advanced assessment requirement.
''',
code='''const items = [
  { name: "Rice", price: 25, quantity: 2 },
  { name: "Water", price: 15, quantity: 1 }
];
function calculateOrderTotal(orderItems) {
  let total = 0;
  for (const item of orderItems) {
    total += item.price * item.quantity;
  }
  return total;
}
console.log(items[0].name, items.length);
console.log("Total:", calculateOrderTotal(items));
items.push({ name: "Banana", price: 10, quantity: 1 });
console.log("Updated:", calculateOrderTotal(items));
items[0].quantity = 1;
console.log("Changed:", calculateOrderTotal(items));
console.log(Array.isArray(items));''',
output='Rice 2\nTotal: 65\nUpdated: 75\nChanged: 50\ntrue',
failure='items[items.length] is beyond the last item. The final valid index is items.length - 1 when the array is nonempty. A misspelled selector returns null; inspect the HTML id and script loading before accessing its properties.',
practice='Add a new object, change one quantity and predict the new total. Test an empty array. During the optional DOM preview, click twice and identify the source, listener and visible effect.',
connection='The later order-form handler will read input, create an object, add it to an array and update the DOM. Every step reuses these Prelim skills.',
questions=[('What index selects the first array item?', '0.'), ('What does an array length count?', 'Its items.'), ('How do you read the price property of item?', 'item.price or item["price"].'), ('What is the total of two ₱25 items and one ₱15 item?', '65.'), ('What does [10, 20][1] evaluate to?', '20.'), ('What does an empty array total to in calculateOrderTotal?', '0.'), ('Why is items[items.length] usually incorrect?', 'The final valid index is length - 1; length is out of range.'), ('Can const item = {price: 25} be followed by item.price = 30?', 'Yes. The binding stays the same while an object property changes.'), ('Which structure suits several order records?', 'An array of objects.'), ('How can a function calculate a total for any supplied order?', 'Accept the array as a parameter, initialize a numeric total, loop through items, add price * quantity and return the total.')],
sources=['arrays','objects','dom','listener','event','loop']),
]

for d in lessons:
    n=d['n']; sid=f'{n:02}'; assessment='10-item quiz' if n%2 else 'Coding activity'
    targets='\n'.join(f'{i}. {s}' for i,s in enumerate(d['targets'],1))
    questions='\n'.join(f'{i}. {q}' for i,(q,a) in enumerate(d.get('questions',[]),1))
    assessment_text = questions if n%2 else d['task'] + '\n\nSuggested 10-point rubric: calculation/function behavior 4, edge case 2, independent change and explanation 2, reproducible files and readable code 2.'
    code=d['code'].strip()
    write(f'examples/prelims/m{sid}.js', code)
    extra = '\n## Event vocabulary preview\n\n'+GLOSSARY+'\n[Open the optional HTML example](../examples/prelims/event-preview.html). This page uses the same array, total function and a click listener.\n' if n==5 else ''
    refs=' · '.join(f'[{key.title()}]({SOURCES[key]})' for key in d['sources'])
    write(f'modules/EDP_M{sid}.md', f'''# EDP Module {sid}: {d['title']}

[Module index](README.md) · [Prelim setup](../examples/prelims/README.md)

**Period:** Prelim · **Meeting:** 60–90 minutes · **Assessment:** {assessment}

## A. Lesson preview

This lesson builds the JavaScript skills needed before writing event-driven interfaces. Work through one small program, predict its output, then change it independently.

### Learning targets

{targets}

**Prerequisites:** {'No JavaScript experience required. An installed browser is enough to begin.' if n==1 else 'Earlier Prelim lessons. Introduce only the new syntax explained here.'}

**Suggested pacing:** 5 minutes recap, 25 minutes explanation and tracing, 15 minutes guided practice, 10 minutes assessment and 5 minutes feedback. Coding meetings may use 15 minutes explanation and 30 minutes coding instead. Add guided practice and feedback for a 90-minute meeting. M05 may use the extra time for its optional DOM preview.

## B. Main lesson

{d['sections'].strip()}

## C. Guided program

[Open m{sid}.js](../examples/prelims/m{sid}.js). From `EDP/examples/prelims`, run `node m{sid}.js`, or paste the code into a fresh browser console. Repeated const declarations in the same console may cause a redeclaration error; reload the page or use a fresh context.

```javascript
{code}
```

Expected console output:

```text
{d['output']}
```

### Common mistake and repair

{d['failure']}

### Guided practice

{d['practice']}

### Connection to event-driven programming

{d['connection']}
{extra}
## D. Assessment and wrap-up

### {assessment}

{assessment_text}

Guided practice is ungraded. Submit only the assigned quiz or coding activity. Summative and periodical exams have separate slots. Explain one line that changes a value and predict one different input before leaving.

## Sources

{refs}
''')

write('examples/prelims/index.html', '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>JavaScript Prelim Console</title>
<script src="app.js" defer></script></head><body>
<h1>JavaScript Prelim Console</h1><p>Open Developer Tools, then Console. Edit app.js, save and reload.</p>
<p><a href="event-preview.html">Optional event preview after Module 5</a></p>
</body></html>''')
write('examples/prelims/app.js', '''console.log("Hello, JavaScript!");
const price = 25;
console.log("Price:", price);''')
write('examples/prelims/event-preview.html', '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Order button event preview</title><script src="event-preview.js" defer></script></head>
<body><h1>Order total</h1><p>Two rice orders at ₱25 each, and one water at ₱15.</p>
<button id="show-order" type="button">Show order total</button>
<p id="message" aria-live="polite">Click the button to calculate.</p>
<p>This is a short preview after JavaScript fundamentals. Inspect event-preview.js for the array, function and listener.</p>
</body></html>''')
write('examples/prelims/event-preview.js', '''const items = [
  { name: "Rice", price: 25, quantity: 2 },
  { name: "Water", price: 15, quantity: 1 }
];
function calculateOrderTotal(orderItems) {
  let total = 0;
  for (const item of orderItems) { total += item.price * item.quantity; }
  return total;
}
const button = document.querySelector("#show-order");
const message = document.querySelector("#message");
let clicks = 0;
function showOrder(event) {
  clicks += 1;
  message.textContent = `Total: ₱${calculateOrderTotal(items)}. Clicks: ${clicks}`;
  console.log(event.type, event.currentTarget.id);
}
if (button !== null && message !== null) {
  button.addEventListener("click", showOrder);
} else {
  console.error("Check the button and paragraph ids in the HTML.");
}''')
write('examples/prelims/README.md', '''# JavaScript Prelim examples

Start here for the revised M01–M05. These examples use plain JavaScript and require no npm packages or TypeScript compiler.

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
''')

rows='\n'.join(f"| {d['n']:02} | [{d['title']}](modules/EDP_M{d['n']:02}.md) | {'10-item quiz' if d['n']%2 else 'Coding activity'} |" for d in lessons)
detail='\n\n'.join(f"## Module {d['n']}: {d['title']}\n\n"+'\n'.join(f'- {x}' for x in d['targets'])+f"\n\n**Guided work:** m{d['n']:02}.js. **EDP connection:** {d['connection']}" for d in lessons)
old=(ARCHIVE/'EDP_compiled contents.md').read_text(encoding='utf-8-sig')
later=old[old.index('## Module 6:'):]
write('EDP_compiled contents.md', f'''# Event-Driven Programming in JavaScript and TypeScript

**Current revision:** 24 November 2026. **Prelims:** JavaScript basics taught across five lessons. **Later:** TypeScript followed by deeper event-driven programming. This replaces the compressed Day 1 refresher approach.

## Course sequence

| Period | Modules | Teaching focus |
| --- | --- | --- |
| Prelim | M01–M05 | Running JavaScript, data types, operators, control structures, functions and scope, arrays and objects. Small optional DOM/listener preview at the end. |
| Midterm | M06–M11 | Begin with a JavaScript-to-TypeScript bridge, then event vocabulary, DOM listeners and event objects, event-loop basics and subsequent event-driven topics as readiness allows. |
| Pre-final | M12–M18 | Existing event-driven applications and architecture material retained for later use. Select depth to match student readiness. |
| Finals | M19–M21 | Review, defense preparation and solo mini-capstone readiness. |

Only the Prelim lessons and their assessments are rewritten in this revision. Later numbered chapters below remain the existing authored reference sequence. Before using M06, teach the bridge below and revisit the earlier event-loop, DOM and Node-event lessons from the archive as needed. Existing later chapters assume that earlier event material, so they are not automatically ready to follow the new Prelim prerequisites unchanged.

## Prelim lesson plan

| Module | Main topic | Assessment |
| --- | --- | --- |
{rows}

Give the fundamentals time to settle. Students first predict output, run code, explain the responsible line and make an independent change. Keep summative-before-periodical exams separate from these five teaching modules. Preserve one quiz on odd modules and one coding activity on even modules; classroom practice remains ungraded.

**Prelim assessment boundary:** No TypeScript syntax, promises, async/await, timer ordering, Node EventEmitter, RxJS, cancellation or architecture. The M05 DOM/listener demonstration and event definitions are orientation only. The later event-driven unit will teach and assess these concepts properly.

{detail}

## Event vocabulary for the later unit

{GLOSSARY}

## JavaScript to TypeScript bridge after Prelims

1. Reuse a familiar JavaScript function before adding syntax. Identify which inputs and return values are numbers, strings or Booleans.
2. Explain inference, explicit annotations and typed parameters/returns. Begin with `function total(price: number, quantity: number): number {{ return price * quantity; }}`.
3. Describe arrays and object shapes, then a simple interface. Introduce union types and null checks before typed DOM selection.
4. Show how the compiler checks a .ts source and emits .js for an HTML page. Load the emitted JavaScript in the browser. Ordinary HTML script tags do not run TypeScript annotations. Running code and type-checking are separate operations.
5. Compare a compile-time type mistake with invalid runtime input. A type annotation does not validate a user's typed text. Introduce safe conversion and runtime checks.
6. Teach DOM selection, addEventListener, callback reference, the event object, input/change/submit/keydown, preventDefault, target/currentTarget and simple bubbling. Then introduce event-loop scheduling with small output traces. Move to typed events only after these checkpoints.

The original M02–M05 lessons are preserved in [the previous Prelim archive](research/archive/prelims-before-2026-11-24/modules/README.md) for later event-driven teaching. Their old Prelim labels describe the earlier plan. Node emitters and other extensions follow the browser event fundamentals.

## Later event-driven chapters retained for subsequent teaching

The M06–M21 material below is retained reference content. Its prerequisite statements referring to the old M01–M05 require the bridge just described. New TypeScript setup and the later meeting-by-meeting sequence can be authored when that unit is prepared. Keep the existing advanced chapters available without requiring their tools during Prelims.

{later}
''')

readme=(ARCHIVE/'README.md').read_text(encoding='utf-8-sig')
write('README.md', '''# Event-driven Programming

**Current teaching focus: JavaScript basics for Prelims.** Students learn to run code, work with data types and operators, use control structures, write functions with clear scope, and process arrays and objects. M05 ends with an optional HTML/DOM listener preview.

- [Current contents and later-course bridge](EDP_compiled%20contents.md)
- [Current lesson index](modules/README.md)
- [Prelim runnable examples and browser setup](examples/prelims/README.md)
- [Instructor teaching guide](instructor/TEACHING_GUIDE.md)
- [Prelim answers and scoring](instructor/ANSWER_KEY.md)

**TypeScript and deeper event-driven programming come after Prelims.** The course retains its event-driven direction. Event, event listener, event object and event loop are introduced as orientation, then developed in the later unit. Browser JavaScript supports event-driven programs while ordinary statements execute sequentially.

The five Prelim lessons and their assessments were revised on 24 November 2026. M06–M21 retain the existing authored material and require the bridge in the contents before teaching. Existing HTML presentation decks, EDP_updated copies, ZIP packages and offline-lab refer to the previous sequence and have not been regenerated for these revised Prelims. Use the linked current notes and examples for this unit.

The previous Prelim notes, contents, guide and answers are preserved in [the archive](research/archive/prelims-before-2026-11-24/README.md). Original runtime/async, DOM and Node-event material remains available there for later teaching. No advanced packages are required for the new Prelim examples.

Finals still use M19 rehearsal, M20 defense preparation and M21 solo mini-capstone readiness. Keep actual summative and periodical exam time separate. Coursework continues to emphasize students' own explanations and independent implementation.
''')

old_index=(ARCHIVE/'modules/README.md').read_text(encoding='utf-8-sig')
later_rows='\n'.join(line for line in old_index.splitlines() if re.match(r'\| (0[6-9]|1\d|2[01]) \|', line))
write('modules/README.md', f'''# EDP teaching module index

**Current Prelim sequence, revised 24 November 2026:** five lessons on JavaScript fundamentals. Start with [the Prelim setup](../examples/prelims/README.md). TypeScript and deeper event-driven work follow later using [the bridge and contents](../EDP_compiled%20contents.md).

## Prelims

| Module | Lesson | Assessment |
| --- | --- | --- |
{rows.replace('(modules/', '(')}

M05's DOM and listener preview is optional orientation and excluded from its quiz. Keep one assessment per lesson and separate summative/periodical exam slots.

## Later authored material

The following lessons retain the earlier event-driven content. Their prerequisites need the TypeScript/browser-event bridge before use. The old Prelim event lessons remain [in the archive](../research/archive/prelims-before-2026-11-24/modules/README.md).

| Module | Lesson | Period | Assessment |
| --- | --- | --- | --- |
{later_rows}

[Instructor guide](../instructor/TEACHING_GUIDE.md) · [Answers](../instructor/ANSWER_KEY.md) · [Quick reference](QUICK_REFERENCE.md)
''')

guide=(ARCHIVE/'instructor/TEACHING_GUIDE.md').read_text(encoding='utf-8-sig')
write('instructor/TEACHING_GUIDE.md', '''# EDP instructor teaching guide

## Current Prelim scope

Revised 24 November 2026. Teach M01 running JavaScript and types, M02 operators, M03 control structures, M04 functions and scope, and M05 arrays and objects. Use examples/prelims; no npm packages, server or TypeScript compiler are required. A browser console is enough, with Node as an optional second execution route.

Use 60–90 minutes per prepared lesson, adjusting to the timetable. First ask students to predict output, then run, explain and modify. If they struggle, repeat a smaller program before introducing another abstraction. Give functions and scope a full lesson rather than compressing all syntax into Day 1.

Odd Prelim lessons have one 10-item quiz, even lessons one coding activity. The answer key now matches those revised lessons. Guided practice is ungraded. M05's DOM/listener preview and four event terms are orientation only and are excluded from the Prelim quiz. Summative and periodical exams need separate slots and papers.

## Event-driven progression after Prelims

Follow the bridge in the compiled contents: familiar JavaScript, TypeScript inference and annotations, typed functions and object shapes, compile/check/run, then DOM events and event objects. Reintroduce event-loop mechanics, async work and Node events using the archived old M02–M05 material as appropriate. Do not jump directly from arrays into the existing typed event bus in M06.

The later M06–M21 lessons retain their old authored content, assessment scheme and finals sequence. Their prerequisites and readiness must be checked against the revised Prelims. Advanced topics are later references until the post-Prelim teaching sequence is prepared. Preserve M19 rehearsal, M20 defense preparation and M21 project readiness.

## Material status

Current Prelim sources are modules/EDP_M01.md through EDP_M05.md and examples/prelims. Older HTML decks, bundled copies, ZIP files, visual guides and offline-lab still reflect the previous sequence. Do not present their old Prelim questions as this unit's assessment. Historical validation reports describe the previous examples only; see PRELIM_VALIDATION.md for current checks.

Before distributing material, use the current module index and answer key together. The earlier guide is preserved under research/archive/prelims-before-2026-11-24. No claim of newly tested TypeScript or advanced examples follows from the Prelim revision.
''')

old_answers=(ARCHIVE/'instructor/ANSWER_KEY.md').read_text(encoding='utf-8-sig')
suffix=old_answers[old_answers.index('## Module 06'):]
keys=[]
for d in lessons:
    if d['n']%2:
        body='\n'.join(f'{i}. {a}' for i,(q,a) in enumerate(d['questions'],1))
    else:
        body='Use the 10-point rubric in the lesson. Accept equivalent implementations.\n\n'+ ('For price 25, quantity 3 and budget 100, total is 75 and remaining budget is 25. After a discount of 5, total is 70 and remaining budget 30. A budget of 50 cannot cover a total of 75.' if d['n']==2 else 'calculateTotal(25, 3) returns 75. calculateChange(100, 75) returns 25. With budget 50 it returns -25, which the explanation should identify as a shortfall. A default quantity of 1 gives a total of 25. A block-body function without return yields undefined. runAction(showMessage) passes the function reference.')
    keys.append(f"## Module {d['n']:02}\n\n{body}")
write('instructor/ANSWER_KEY.md', '# EDP instructor answers and scoring\n\nM01–M05 updated 24 November 2026 for JavaScript fundamentals. Odd Prelim quizzes each contain 10 items at one point per item. Follow institutional weighting. M05 preview event terms are excluded. M06 onward retains earlier answers for the later unit.\n\n'+'\n\n'.join(keys)+'\n\n'+suffix)

old_coverage=(ARCHIVE/'instructor/COVERAGE_MAP.md').read_text(encoding='utf-8-sig')
suffix=old_coverage[old_coverage.index('## M06:'):]
write('instructor/COVERAGE_MAP.md', '# EDP coverage map\n\nPrelim coverage revised 24 November 2026. The later reference coverage is retained below and needs the bridge in the compiled contents.\n\n'+detail.replace('## Module ', '## M')+'\n\n'+suffix)
old_glossary=(ARCHIVE/'modules/QUICK_REFERENCE.md').read_text(encoding='utf-8-sig')
write('modules/QUICK_REFERENCE.md', '# EDP quick reference and glossary\n\n[Module index](README.md)\n\n## Beginner event vocabulary\n\n'+GLOSSARY+'\n## Later-course reference glossary\n\n'+old_glossary.split('[Module index](README.md)',1)[1])

for rel, notice in [
    ('examples/README.md', '**Current Prelims:** use [the new plain-JavaScript examples](prelims/README.md). The setup and m01–m05 filenames below describe the earlier advanced sequence and are retained for later teaching.'),
    ('instructor/VALIDATION.md', '**Prelim revision, 24 November 2026:** this report describes the previous examples. Current Prelim checks are recorded in [PRELIM_VALIDATION.md](PRELIM_VALIDATION.md).'),
]:
    p=ROOT/rel; text=p.read_text(encoding='utf-8-sig')
    if notice not in text:
        first,sep,rest=text.partition('\n')
        write(rel, first+'\n\n'+notice+'\n'+rest)

# Keep the later TypeScript bridge and the confirmed lab environment visible.
for rel in ['README.md', 'modules/README.md', 'instructor/TEACHING_GUIDE.md']:
    p = ROOT / rel
    content = p.read_text(encoding='utf-8')
    content += '\n## Computer lab and TypeScript bridge\n\nAll computer-lab PCs already have Node.js installed. Use `node` as the main Prelim execution route, and a browser for the HTML/DOM preview. TypeScript packages still need separate preparation.\n\n'
    guide = 'modules/TYPESCRIPT_STARTER_GUIDE.md' if rel == 'README.md' else ('TYPESCRIPT_STARTER_GUIDE.md' if rel.startswith('modules/') else '../modules/TYPESCRIPT_STARTER_GUIDE.md')
    content += f'[TypeScript starter guide for after Prelims]({guide}) covers setup, inference, types, tuples, interfaces, typed functions, narrowing, checking, compiling and the toggleTask challenge.\n'
    write(rel, content)

p = ROOT / 'EDP_compiled contents.md'
content = p.read_text(encoding='utf-8')
content = content.replace('## JavaScript to TypeScript bridge after Prelims', '## JavaScript to TypeScript bridge after Prelims\n\nUse the [TypeScript starter guide](modules/TYPESCRIPT_STARTER_GUIDE.md) and its complete practice file. All lab PCs already have Node.js; the guide prepares the additional compiler and runner packages.')
content = content.replace('New TypeScript setup and the later meeting-by-meeting sequence can be authored when that unit is prepared.', 'The TypeScript starter guide now supplies the setup and basic-type bridge. The later meeting-by-meeting event-driven sequence still needs to be aligned when that unit is prepared.')
content = content.replace('Choose let or const and identify the type of a value.', 'Compare var, let and const, choose an appropriate declaration, and identify the type of a value.')
write('EDP_compiled contents.md', content)

p = ROOT / 'examples/prelims/README.md'
content = p.read_text(encoding='utf-8')
content = content.replace('## Browser route', 'All computer-lab PCs already have Node.js installed. The main lab workflow is `node m01.js`, then the next lesson file. Use the browser for the DOM preview.\n\n## Browser route')
content += '\n## Declaration comparison\n\nRun `node declarations.js` for var/let/const reassignment, function versus block scope, hoisting, temporal dead zones and const object mutation. Expected ReferenceError and TypeError cases are caught and labelled. Revisit the function examples during Module 4.\n\n[TypeScript starter guide after Prelims](../../modules/TYPESCRIPT_STARTER_GUIDE.md)\n'
write('examples/prelims/README.md', content)

p = ROOT / 'modules/EDP_M01.md'
content = p.read_text(encoding='utf-8').replace('Choose let or const and identify the type of a value.', 'Compare var, let and const, choose an appropriate declaration, and identify the type of a value.')
content = content.replace('No JavaScript experience required. An installed browser is enough to begin.', 'No JavaScript experience required. Node.js is already installed on all computer-lab PCs; a browser provides the console and HTML preview route.')
write('modules/EDP_M01.md', content)

p = ROOT / 'modules/EDP_M04.md'
content = p.read_text(encoding='utf-8').replace('### Scope\n', '### Scope\n\nRevisit the [var/let/const comparison](EDP_M01.md#var-let-and-const) and run [declarations.js](../examples/prelims/declarations.js). Trace the var binding outside its if block, then the ReferenceError for the let binding outside that block.\n')
write('modules/EDP_M04.md', content)

p = ROOT / 'modules/EDP_M06.md'
content = p.read_text(encoding='utf-8-sig')
notice = '**Prerequisite bridge after the revised Prelims:** complete the [TypeScript starter guide](TYPESCRIPT_STARTER_GUIDE.md), then the browser-event and event-loop bridge in the compiled contents before this existing typed-event lesson. The earlier Prelim event material is preserved in the archive.'
if notice not in content:
    first, sep, rest = content.partition('\n')
    write('modules/EDP_M06.md', first+'\n\n'+notice+'\n'+rest)

print(json.dumps({'updated_prelim_modules':5,'quiz_items':30,'console_examples':5,'archive':str(ARCHIVE)}))
