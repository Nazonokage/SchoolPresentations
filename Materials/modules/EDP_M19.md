# EDP Module 19: Fundamentals Review and Debugging Practice

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M19.html)

**Period:** Finals · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

Review JavaScript, TypeScript basics, DOM operations and handlers. Repair common mistakes using small reproducible cases.

### Learning targets

1. Explain read the failure using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Read the failure

Reproduce one error at a time. Read console messages, inspect the current input and identify the responsible function. Avoid changing unrelated lines until the cause is understood.

### Common JavaScript mistakes

Look for string arithmetic, assignment inside conditions, missing return statements and variables reset inside handlers. Use a tiny input with a known expected output.

### Common DOM mistakes

Inspect selector spelling, script loading order, null selections and repeated listener setup. Check the data array as well as the visible rows.

### Prove the repair

Repeat the failing case, a successful case and one boundary case. Explain the repaired line. Type-check a TypeScript file separately from running it.

## C. Guided program

From examples/basics, run `node m19.js`.

[Complete source](../examples/basics/m19.js)

```javascript
function calculateTotal(price, quantity) {
  return price * quantity;
}
function calculateChange(budget, total) {
  return budget - total;
}
const quantityText = "3";
const quantity = Number(quantityText);
const total = calculateTotal(25, quantity);
console.log("Total:", total);
console.log("Change:", calculateChange(100, total));
```

### Expected behavior

```text
Total: 75
Change: 25
```

### Common mistake and repair

A program can finish without an exception and still calculate the wrong result. Compare actual output with a known expected value.

### Guided practice

Explain the correct program, then deliberately remove a return and observe the failure. Repair it and show success again. Rehearse one missing-selector and one invalid-input diagnosis using the earlier pages.

## D. Assessment and wrap-up

### 10-item quiz

1. What type does an input value have?
2. Which declaration suits a changing counter?
3. What is the first array index?
4. What is calculateTotal(25, 3)?
5. What is calculateChange(100, 75)?
6. What is "3" + 1?
7. What does a missing return commonly produce?
8. What does a failed querySelector produce?
9. How can you check TypeScript without emitting JavaScript?
10. What evidence should follow a bug repair?



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
