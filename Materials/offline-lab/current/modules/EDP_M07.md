# EDP Module 07: TypeScript Types and Functions

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M07.html)

**Period:** Midterm · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

Use inference and annotations for primitive values. Add parameter and return types to familiar functions and repair compiler errors.

### Learning targets

1. Explain inference using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Inference

A variable initialized with a number can be inferred as number. An annotation makes an expected type explicit. Use lowercase string, number and boolean for primitive values.

### Typed parameters

Parameters describe the values a function expects. A number parameter does not automatically convert a string such as "25". Convert user input deliberately before calling the function.

### Return types

A : number annotation describes a numeric return value. A function used only for printing can have a void return type. Return and console.log still serve different purposes.

### Reading an error

Find the source file and line in the compiler message, identify the expected and actual types, then change the input or the design. Avoid adding any merely to silence a mistake.

## C. Guided program

From examples/basics, run `npm run check`, then `npm run build`, then `node dist/m07.js`. After installing tsx, `npx tsx m07.ts` is the quick execution route; it does not replace the check.

[Complete source](../examples/basics/m07.ts)

```typescript
let learner7: string = "Alex";
let completed7 = 1;
const ready7: boolean = true;
function double7(value: number): number {
  return value * 2;
}
function greet7(name: string): void {
  console.log(`Hello, ${name}`);
}
greet7(learner7);
console.log(double7(completed7), ready7);
```

### Expected behavior

```text
Hello, Alex
2 true
```

### Common mistake and repair

A function with a block body can accidentally omit return. The checker helps when an explicit return type requires a value.

### Guided practice

Add a typed affordability function that accepts budget and total and returns a Boolean. Predict the checker result for passing "100" instead of 100.

## D. Assessment and wrap-up

### 10-item quiz

1. What type is inferred for let count = 1?
2. Which annotation represents text?
3. What does a : boolean return annotation describe?
4. What does double7(3) return?
5. Does a number annotation convert "3" to 3?
6. Which return type suits a function used only for printing?
7. Why is completed7 = "two" a type error?
8. Does tsx replace a full type check?
9. How can a function declare that it returns a number?
10. What should you inspect first in a compiler error?



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
