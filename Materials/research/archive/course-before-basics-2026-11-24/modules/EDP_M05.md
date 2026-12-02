# EDP Module 05: Arrays and Objects with a DOM and Events Preview

[Module index](README.md) · [Prelim setup](../examples/prelims/README.md)

**Period:** Prelim · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

This lesson builds the JavaScript skills needed before writing event-driven interfaces. Work through one small program, predict its output, then change it independently.

### Learning targets

1. Read and update array items and object properties.
2. Combine a loop and a function to process an array of objects.
3. Recognize an HTML element, a DOM selection and a registered listener.

**Prerequisites:** Earlier Prelim lessons. Introduce only the new syntax explained here.

**Suggested pacing:** 5 minutes recap, 25 minutes explanation and tracing, 15 minutes guided practice, 10 minutes assessment and 5 minutes feedback. Coding meetings may use 15 minutes explanation and 30 minutes coding instead. Add guided practice and feedback for a 90-minute meeting. M05 may use the extra time for its optional DOM preview.

## B. Main lesson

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

## C. Guided program

[Open m05.js](../examples/prelims/m05.js). From `EDP/examples/prelims`, run `node m05.js`, or paste the code into a fresh browser console. Repeated const declarations in the same console may cause a redeclaration error; reload the page or use a fresh context.

```javascript
const items = [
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
console.log(Array.isArray(items));
```

Expected console output:

```text
Rice 2
Total: 65
Updated: 75
Changed: 50
true
```

### Common mistake and repair

items[items.length] is beyond the last item. The final valid index is items.length - 1 when the array is nonempty. A misspelled selector returns null; inspect the HTML id and script loading before accessing its properties.

### Guided practice

Add a new object, change one quantity and predict the new total. Test an empty array. During the optional DOM preview, click twice and identify the source, listener and visible effect.

### Connection to event-driven programming

The later order-form handler will read input, create an object, add it to an array and update the DOM. Every step reuses these Prelim skills.

## Event vocabulary preview


| Term | Beginner explanation | Example or detail |
| --- | --- | --- |
| Event | A signal dispatched when something happens | `click`, `load`, `keydown` |
| Event listener | A function registered to run when a specific event occurs | `button.addEventListener("click", showMessage)` |
| Event object | An object carrying details about the occurrence | `event.target`, `event.currentTarget`, `event.key` on keyboard events, `event.clientX` on mouse events |
| Event loop | The host coordinates queued work so an eligible callback can run after current synchronous work finishes | A click handler waits while the current code is running. Microtasks also affect scheduling. |

`target` identifies the element where an event originated, while `currentTarget` identifies the element whose listener is currently executing. Available properties depend on the event type. A keyboard event has `key`; a basic `Event` does not promise mouse coordinates.

JavaScript supports event-driven programs. Ordinary JavaScript statements still execute in sequence, and browser APIs supply DOM events and scheduling. Registering a listener does not immediately call it. A handler runs its synchronous code to completion before another queued task runs.

The event-loop description is a beginner model. Detailed tasks, microtasks and timer ordering belong to the later event-driven unit. Events can also be dispatched synchronously by code, so every event does not necessarily wait in a task queue.

[Open the optional HTML example](../examples/prelims/event-preview.html). This page uses the same array, total function and a click listener.

## D. Assessment and wrap-up

### 10-item quiz

1. What index selects the first array item?
2. What does an array length count?
3. How do you read the price property of item?
4. What is the total of two PHP 25 items and one PHP 15 item?
5. What does [10, 20][1] evaluate to?
6. What does an empty array total to in calculateOrderTotal?
7. Why is items[items.length] usually incorrect?
8. Can const item = {price: 25} be followed by item.price = 30?
9. Which structure suits several order records?
10. How can a function calculate a total for any supplied order?

Guided practice is ungraded. Submit only the assigned quiz or coding activity. Summative and periodical exams have separate slots. Explain one line that changes a value and predict one different input before leaving.

## Sources

[Arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array) · [Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects) · [Dom](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction) · [Listener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) · [Event](https://developer.mozilla.org/en-US/docs/Web/API/Event) · [Loop](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model)
