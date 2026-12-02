# EDP Module 18: Building a Small Event-Driven Application

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M18.html)

**Period:** Pre-final · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

Combine functions, validation, arrays, DOM updates and listeners. Separate calculation, state changes and rendering in one manageable application.

### Learning targets

1. Explain a manageable feature using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### A manageable feature

The reference application accepts order quantities at a fixed unit price. It stores valid orders in memory, displays rows and calculates a total. Reloading resets the data; persistence is not required.

### The event path

A form submission starts the handler. It reads text, validates a positive whole quantity, updates the array and calls render. Invalid input returns before changing the array.

### Separate responsibilities

total calculates a number from current state. render displays the current records. The submit handler coordinates input and updates. Explain these responsibilities before adding another feature.

### Independent implementation

Add one feature you can explain, such as a reset button, removable order or adjustable price. Show success, invalid input and a repeated interaction. A small correct application is enough.

## C. Guided program

Open [m18.html](../examples/basics/m18.html) in a browser. Keep its m18.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m18.js)

```javascript
const form = document.querySelector("#order-form");
const input = document.querySelector("#quantity");
const list = document.querySelector("#orders");
const message = document.querySelector("#message");
let orders = [];
let nextId = 1;
function total() {
  let sum = 0;
  for (const order of orders) sum += order.quantity * 25;
  return sum;
}
function render() {
  list.replaceChildren();
  for (const order of orders) {
    const row = document.createElement("li");
    row.textContent = `Order ${order.id}: ${order.quantity} item(s)`;
    list.append(row);
  }
  message.textContent = `Orders: ${orders.length}. Total: ₱${total()}`;
}
form.addEventListener("submit", event => {
  event.preventDefault();
  const text = input.value.trim();
  const quantity = Number(text);
  if (text === "" || !Number.isInteger(quantity) || quantity <= 0) {
    message.textContent = "Enter a positive whole quantity.";
    return;
  }
  orders.push({ id: nextId++, quantity });
  input.value = "";
  render();
});
render();
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M18: Building a Small Event-Driven Application</title>
<script src="m18.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Building a Small Event-Driven Application</h1>
<form id="order-form" novalidate>
<label>Quantity <input id="quantity" type="text">
</label>
<button type="submit">Add order</button>
</form>
<ul id="orders">
</ul>
<p id="message" aria-live="polite">
</p>
</body>
</html>
```

### Expected behavior

```text
Submit 2 then 1: two rows, Orders: 2. Total: ₱75. Invalid input adds no row.
```

### Common mistake and repair

Updating only the paragraph without updating the orders array makes the next render restore the old data. Change state deliberately, then render.

### Guided practice

Build the reference application, independently add one feature, and document how to run it. Demonstrate a valid submission, rejected input and repeated submissions. Explain the state and render path.

## D. Assessment and wrap-up

### Coding activity

Build the reference application, independently add one feature, and document how to run it. Demonstrate a valid submission, rejected input and repeated submissions. Explain the state and render path.

Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
