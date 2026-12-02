# EDP Module 02: Arithmetic and Other Operators

[Module index](README.md) · [Prelim setup](../examples/prelims/README.md)

**Period:** Prelim · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

This lesson builds the JavaScript skills needed before writing event-driven interfaces. Work through one small program, predict its output, then change it independently.

### Learning targets

1. Calculate results using arithmetic and assignment operators.
2. Compare values with strict equality and relational operators.
3. Combine Boolean conditions and explain simple type conversion.

**Prerequisites:** Earlier Prelim lessons. Introduce only the new syntax explained here.

**Suggested pacing:** 5 minutes recap, 25 minutes explanation and tracing, 15 minutes guided practice, 10 minutes assessment and 5 minutes feedback. Coding meetings may use 15 minutes explanation and 30 minutes coding instead. Add guided practice and feedback for a 90-minute meeting. M05 may use the extra time for its optional DOM preview.

## B. Main lesson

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

## C. Guided program

[Open m02.js](../examples/prelims/m02.js). From `EDP/examples/prelims`, run `node m02.js`, or paste the code into a fresh browser console. Repeated const declarations in the same console may cause a redeclaration error; reload the page or use a fresh context.

```javascript
const price = 25;
const quantity = 3;
const total = price * quantity;
let budget = 100;
budget -= total;
console.log(total, budget);
console.log(7 / 2, 7 % 2, 2 ** 3);
console.log(2 + 3 * 4, (2 + 3) * 4);
console.log(5 === "5", Number("5") === 5);
console.log(total <= 100 && quantity > 0);
console.log("25" + 5, Number("25") + 5);
```

Expected console output:

```text
75 25
3.5 1 8
14 20
false true
true
255 30
```

### Common mistake and repair

A calculation that produces "255" instead of 30 probably used a string with +. Inspect typeof and convert the input. Division by zero produces Infinity for a nonzero finite numerator; later user-facing calculations should reject a zero divisor.

### Guided practice

Predict 10 - 3 * 2, then change the grouping. Write a Boolean expression for a quantity greater than zero and a budget at least as large as the total.

### Connection to event-driven programming

A future Calculate button will call a function containing these same operators. First make the calculation correct without a button.

## D. Assessment and wrap-up

### Coding activity

Create a console canteen calculator using price, quantity and budget. Print the total, remaining budget and a Boolean showing affordability. Independently add a discount amount and recompute. Demonstrate both sufficient and insufficient budgets. Explain one string-concatenation bug and its repair.

Suggested 10-point rubric: calculation/function behavior 4, edge case 2, independent change and explanation 2, reproducible files and readable code 2.

Guided practice is ungraded. Submit only the assigned quiz or coding activity. Summative and periodical exams have separate slots. Explain one line that changes a value and predict one different input before leaving.

## Sources

[Operators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_operators) · [Types](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Data_structures)
