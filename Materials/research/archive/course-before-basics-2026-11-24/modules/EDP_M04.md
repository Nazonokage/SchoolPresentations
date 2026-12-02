# EDP Module 04: Functions, Parameters, Return Values and Scope

[Module index](README.md) · [Prelim setup](../examples/prelims/README.md)

**Period:** Prelim · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

This lesson builds the JavaScript skills needed before writing event-driven interfaces. Work through one small program, predict its output, then change it independently.

### Learning targets

1. Define and call a function with arguments.
2. Distinguish returning a value from printing one.
3. Explain block scope, outer state and a callback reference.

**Prerequisites:** Earlier Prelim lessons. Introduce only the new syntax explained here.

**Suggested pacing:** 5 minutes recap, 25 minutes explanation and tracing, 15 minutes guided practice, 10 minutes assessment and 5 minutes feedback. Coding meetings may use 15 minutes explanation and 30 minutes coding instead. Add guided practice and feedback for a 90-minute meeting. M05 may use the extra time for its optional DOM preview.

## B. Main lesson

### Defining and calling functions

A function groups instructions under a reusable name. Parameters are local names in the definition, and arguments are values supplied at the call. `function calculateTotal(price, quantity) { return price * quantity; }` defines the behavior. `calculateTotal(25, 3)` calls it and evaluates to 75.

### Return values and output

`return` ends the current function and supplies a value to the caller. `console.log` prints a value for observation. A function that reaches its end without returning a value yields undefined. Keep calculations reusable by returning their result, then decide how to display it at the call site. A default parameter such as `quantity = 1` applies when that argument is omitted or undefined.

### Function expressions and arrow functions

`const double = function (value) { return value * 2; };` stores a function in a variable. `const double = value => value * 2;` is a concise arrow function with an expression return. With a block body, write return explicitly when a result is needed. This lesson uses arrows for simple callbacks; detailed this binding is later reading.

### Scope

Revisit the [var/let/const comparison](EDP_M01.md#var-let-and-const) and run [declarations.js](../examples/prelims/declarations.js). Trace the var binding outside its if block, then the ReferenceError for the let binding outside that block.

Scope determines where a name is available. `let` and `const` declared inside a block stay inside it. Function parameters and local variables belong to that function invocation. A function can read an outer variable through lexical scope. Give calculation functions explicit inputs so they are easier to explain and reuse. A const object may still have mutable properties, as Module 5 demonstrates.

### Callback references

A callback is a function supplied for another operation to call. `showMessage` refers to a function, while `showMessage()` calls it now. A callback does not automatically mean asynchronous work. Later, an event listener receives the function reference and calls it when the event occurs. For now, observe the distinction with a direct helper call.

## C. Guided program

[Open m04.js](../examples/prelims/m04.js). From `EDP/examples/prelims`, run `node m04.js`, or paste the code into a fresh browser console. Repeated const declarations in the same console may cause a redeclaration error; reload the page or use a fresh context.

```javascript
function calculateTotal(price, quantity = 1) {
  return price * quantity;
}
const formatTotal = amount => `PHP ${amount}`;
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
}
```

Expected console output:

```text
PHP 75
25
Order
Count: 2
Inside block
```

### Common mistake and repair

`const total = () => { 25 * 3; };` returns undefined because a block body needs return. Reading localMessage outside its block causes a ReferenceError. Passing showMessage() invokes the function immediately instead of passing its reference.

### Guided practice

Write calculateChange(budget, total) with a returned result. Write an arrow formatter. Explain which count binding increase changes, and why localMessage is available only inside its block.

### Connection to event-driven programming

An event handler is a function. Its parameters can receive event details, and its scope can retain page state between clicks.

## D. Assessment and wrap-up

### Coding activity

Create calculateTotal(price, quantity) and calculateChange(budget, total), then call them with two different orders. Keep arithmetic in the functions and printing outside them. Independently add a default quantity. Demonstrate an insufficient-budget case and explain a missing-return bug. Finish by passing a named function to runAction without parentheses.

Suggested 10-point rubric: calculation/function behavior 4, edge case 2, independent change and explanation 2, reproducible files and readable code 2.

Guided practice is ungraded. Submit only the assigned quiz or coding activity. Summative and periodical exams have separate slots. Explain one line that changes a value and predict one different input before leaving.

## Sources

[Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)
