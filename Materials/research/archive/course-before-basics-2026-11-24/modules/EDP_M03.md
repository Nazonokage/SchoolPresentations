# EDP Module 03: Control Structures and Loops

[Module index](README.md) · [Prelim setup](../examples/prelims/README.md)

**Period:** Prelim · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

This lesson builds the JavaScript skills needed before writing event-driven interfaces. Work through one small program, predict its output, then change it independently.

### Learning targets

1. Choose a branch with if/else or switch.
2. Trace for, while and for...of loops.
3. Repair an incorrect condition or a loop that fails to stop.

**Prerequisites:** Earlier Prelim lessons. Introduce only the new syntax explained here.

**Suggested pacing:** 5 minutes recap, 25 minutes explanation and tracing, 15 minutes guided practice, 10 minutes assessment and 5 minutes feedback. Coding meetings may use 15 minutes explanation and 30 minutes coding instead. Add guided practice and feedback for a 90-minute meeting. M05 may use the extra time for its optional DOM preview.

## B. Main lesson

### Conditional branches

`if (condition) { ... }` executes a block when its condition is truthy. `else if` checks another condition when the earlier one failed, and `else` handles the remaining case. Trace the conditions in order. Use braces consistently. A condition such as `score >= 75` compares, while `score = 75` assigns and can silently produce incorrect logic.

### Multiple named cases

`switch` selects a matching case using strict equality. Use `break` to leave the switch when fall-through is not intended, and `default` for an unmatched value. Prefer if/else for numeric ranges and switch for a few explicit values such as menu choices.

### Repeating a known number of times

`for (let i = 1; i <= 3; i++)` initializes a counter once, checks the condition before each iteration and updates the counter after the body. It visits 1, 2 and 3. Changing `<=` to `<` changes the boundary. `break` stops a loop; `continue` skips the rest of the current iteration.

### Repeating while a condition holds

`while` checks before the body and may run zero times. `do...while` checks after the body and therefore runs at least once. Ensure progress toward a false condition. A loop that never yields can freeze a browser page. It should never be used to wait for a click.

`for...of` visits the values of an iterable. A string works now, and Module 5 uses the same syntax for arrays. Do not confuse it with `for...in`, which enumerates property keys.

## C. Guided program

[Open m03.js](../examples/prelims/m03.js). From `EDP/examples/prelims`, run `node m03.js`, or paste the code into a fresh browser console. Repeated const declarations in the same console may cause a redeclaration error; reload the page or use a fresh context.

```javascript
const budget = 50;
const total = 60;
if (budget >= total) {
  console.log("Order accepted");
} else {
  console.log("Need more budget");
}
const choice = "water";
switch (choice) {
  case "water": console.log("PHP 15"); break;
  case "juice": console.log("PHP 25"); break;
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
for (const letter of "JS") { console.log(letter); }
```

Expected console output:

```text
Need more budget
PHP 15
Sum: 6
Remaining: 2
Remaining: 1
J
S
```

### Common mistake and repair

A while loop with no counter update may run forever. Stop execution, inspect initialization, condition and update, then use a small bounded example. A missing switch break can run the next case as well.

### Guided practice

Change the budget to 100 and predict the selected branch. Change the for loop to sum 1 through 5. Add a new menu case and an unavailable-choice test.

### Connection to event-driven programming

A handler later uses if/else to validate input. Loops process existing data; listeners let the browser notify us about future interactions.

## D. Assessment and wrap-up

### 10-item quiz

1. What does an else block represent?
2. Which structure suits a few named menu choices?
3. Can a while loop run zero times?
4. What is the sum of 1, 2 and 3?
5. How often does for (let i = 0; i < 3; i++) run?
6. What values does for...of visit in "JS"?
7. Why is if (score = 75) usually a bug?
8. What can happen when a while counter never changes?
9. Which condition accepts scores of 75 and above?
10. Should a loop continuously wait for a button click?

Guided practice is ungraded. Submit only the assigned quiz or coding activity. Summative and periodical exams have separate slots. Explain one line that changes a value and predict one different input before leaving.

## Sources

[Control](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling) · [Loops](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration)
