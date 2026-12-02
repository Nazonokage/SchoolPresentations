# Current EDP answers and scoring

Revised for all 21 basic modules on 24 November 2026. Odd quizzes through M19 have 10 items at one point each. M20 has 20 applied items plus two essays. Accept equivalent accurate wording and behavior.

## Module 01: Running JavaScript, Variables and Data Types

1. The Developer Tools Console.
2. let.
3. No. They are string and number.
4. "boolean".
5. "undefined".
6. 15.
7. const prevents reassignment of that binding.
8. It returns "object" because of a historical language behavior; check null explicitly.
9. node m01.js.
10. Number.isNaN(Number("oops")) returns true.

## Module 02: Arithmetic and Other Operators

Create a console canteen calculator using price, quantity and budget. Print the total, remaining budget and a Boolean showing affordability. Independently add a discount amount and recompute. Demonstrate both sufficient and insufficient budgets. Explain one string-concatenation bug and its repair.

Suggested 10-point rubric: calculation/function behavior 4, edge case 2, independent change and explanation 2, reproducible files and readable code 2.

Expected reference behavior: 75 25
3.5 1 8
14 20
false true
true
255 30

## Module 03: Control Structures and Loops

1. The alternative when the preceding if/else-if conditions do not hold.
2. switch, although if/else is also valid.
3. Yes, if its condition is false at the first check.
4. 6.
5. Three times.
6. "J", then "S".
7. It assigns instead of comparing.
8. The loop may never terminate and can block the page.
9. score >= 75.
10. No. Register a listener later; a busy loop blocks the page.

## Module 04: Functions, Parameters, Return Values and Scope

Create calculateTotal(price, quantity) and calculateChange(budget, total), then call them with two different orders. Keep arithmetic in the functions and printing outside them. Independently add a default quantity. Demonstrate an insufficient-budget case and explain a missing-return bug. Finish by passing a named function to runAction without parentheses.

Suggested 10-point rubric: calculation/function behavior 4, edge case 2, independent change and explanation 2, reproducible files and readable code 2.

Expected reference behavior: ₱75
25
Order
Count: 2
Inside block

## Module 05: Arrays and Objects with a DOM and Events Preview

1. 0.
2. Its items.
3. item.price or item["price"].
4. 65.
5. 20.
6. 0.
7. The final valid index is length - 1; length is out of range.
8. Yes. The binding stays the same while an object property changes.
9. An array of objects.
10. Accept the array as a parameter, initialize a numeric total, loop through items, add price * quantity and return the total.

## Module 06: Getting Started with TypeScript

Set up the practice folder, check this file, run it, and compile it. Independently add a typed calculateChange function. Introduce one wrong argument type, observe the checker message, then repair it.

Expected reference behavior: Total: 75

## Module 07: TypeScript Types and Functions

1. number.
2. string.
3. A Boolean return value.
4. 6.
5. No.
6. void.
7. The variable was inferred as number.
8. No; run tsc --noEmit separately.
9. Add : number after the parameter list.
10. The source file, line, expected type and actual value/type.

## Module 08: TypeScript Arrays, Objects and Narrowing

Create a Task interface and a toggleTask function. Toggle twice, show that the original object is unchanged, and independently add an optional category property. Explain a union-type check.

Expected reference behavior: 2 95
true true
TASK-1 42

## Module 09: HTML and DOM Basics

1. Document Object Model.
2. Inside the browser page.
3. An element with id="message".
4. null.
5. textContent.
6. defer.
7. Node does not provide a browser DOM by default.
8. value.
9. Adds the ready class; CSS controls its appearance.
10. Check the selection for null and verify the selector/loading order.

## Module 10: Events and Event Listeners

Build the counter. Independently add a reset button and handler. Show two increments, a reset, and another increment. Explain the variable storing the count and the line updating the page.

Expected reference behavior: Initial display: Count: 0. Two clicks produce Count: 2. Each activation logs click.

## Module 11: Inputs, Forms and Submission Events

1. string.
2. input.
3. On the form.
4. 75.
5. 0.
6. Cancels the default form submission/reload action.
7. Blank text becomes zero and could otherwise look like supplied input.
8. It also handles form submission through the keyboard.
9. Reject it with a useful message in this example.
10. No.

## Module 12: Event Objects, Keyboard and Mouse Events

Build a key inspector and nested-button inspector. Independently display event.type. Test a letter, Enter and a click on the label. Explain target versus currentTarget.

Expected reference behavior: Pressing Enter in the input displays Key: Enter. Clicking the nested label displays Target: label; listener: inspect. Coordinates depend on the click.

## Module 13: Conditions and Validation Inside Handlers

1. After validation succeeds.
2. To recognize whitespace-only input as blank.
3. Ends the current handler invocation.
4. Yes.
5. No.
6. NaN.
7. It also rejects valid zero.
8. No.
9. Use Number.isInteger along with the other checks.
10. Leave it unchanged.

## Module 14: Arrays, Objects and Dynamic Page Content

Build the list and demonstrate adding two records and removing one. Independently add a visible item count. Explain the array, stable id and render function.

Expected reference behavior: Adding Read and Practice displays two rows. Removing Read leaves Practice. A blank title adds nothing.

## Module 15: Scope, Shared State and Listener Cleanup

1. In the enclosing scope rather than reset inside the handler.
2. The same increase function reference.
3. Remove the listener after its first invocation.
4. 2.
5. They no longer invoke increase.
6. No, identical type/callback/capture registrations on that target are not duplicated.
7. Each newly created function is a different reference.
8. No.
9. Lexical scope.
10. Register the original function again.

## Module 16: Event Flow, Bubbling and Delegation

Build the delegated list. Add a row after setup, click its nested span and verify only that row disappears. Explain target versus currentTarget and independently add a second button action.

Expected reference behavior: Add two items. Clicking the nested text of item 1 removes only its row and displays Removed: 1. The parent listener also handles later-added items.

## Module 17: The Event Loop and Basic Timers

1. Active function calls.
2. No.
3. Milliseconds.
4. A, C, B.
5. No.
6. It does not run in this example.
7. clearTimeout with its handle.
8. clearInterval with its handle.
9. No.
10. It occupies the thread so queued handlers and rendering cannot proceed normally.

## Module 18: Building a Small Event-Driven Application

Build the reference application, independently add one feature, and document how to run it. Demonstrate a valid submission, rejected input and repeated submissions. Explain the state and render path.

Expected reference behavior: Submit 2 then 1: two rows, Orders: 2. Total: ₱75. Invalid input adds no row.

## Module 19: Fundamentals Review and Debugging Practice

1. string.
2. let.
3. 0.
4. 75.
5. 25.
6. "31".
7. undefined.
8. null.
9. Run npx tsc --noEmit in the configured project.
10. Repeat the failing case and show successful and boundary behavior with an explanation.

## Module 20: Applied Knowledge and Project Explanation

1. Read text, validate, update state, then render.
2. orders may be reassigned; the form binding is not reassigned.
3. Inspect the value and typeof; convert numeric text deliberately.
4. Sum quantity * unit price for the stored orders.
5. For validation, decisions and loops over records.
6. The caller can reuse it instead of coupling calculation to display.
7. The array stores multiple records; an object stores one record's properties.
8. Static descriptions and checks of expected types.
9. No.
10. The matching element may not exist.
11. Registration needs a function reference, not the result of calling it now.
12. Details about the occurrence, such as source or key.
13. Originating target versus element whose listener is running.
14. Cancels the default submission action.
15. Invalid input should not enter the stored state.
16. To make the display reflect the new state.
17. Pass its original reference with the matching event type and capture setting.
18. The stable parent receives bubbling clicks and locates the relevant child.
19. Current work and host scheduling can delay it.
20. Its data resets on reload or process restart unless persistence is added.

Each essay: accurate explanation 2, concrete code example 1, justified reasoning 1, observable evidence 1.

## Module 21: Solo Mini-Capstone and Final Readiness

Submit a solo project with source, README and evidence. Explain a personal change, identify the event path, show invalid input cannot corrupt state, and state a limitation. Use your instructor's announced due date and submission channel.

Expected reference behavior: The starter displays Orders: 0. Total: ₱0. Add a valid order to demonstrate your chosen modification.

Suggested 20-point project rubric: working core 6, validation 4, independent change 4, explanation 4, reproducible setup 2. Apply institutional weighting.
