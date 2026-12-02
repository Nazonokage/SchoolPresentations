# EDP Module 21: Solo Mini-Capstone and Final Readiness

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M21.html)

**Period:** Finals · **Meeting:** 60–90 minutes · **Assessment:** Solo mini-capstone

## A. Lesson preview

Complete a small project and prepare runnable files, setup instructions, success/failure demonstrations and an explanation of an independent modification.

### Learning targets

1. Explain choose a small project using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Choose a small project

Choose a task list, order calculator, quiz interface, grade checker, attendance list, expense list, signup form, countdown, stock counter or keyboard practice page. Keep the core behavior small enough to explain.

### Minimum behavior

Use HTML controls, registered listeners, a reusable function, at least one meaningful validation rule and visible output. Use an array or object where the chosen problem needs records or related state.

### Package the work

Include HTML, JavaScript, any CSS and a README with exact opening or running instructions. For TypeScript, include source, configuration, dependencies and emitted browser JavaScript. Confirm file paths after copying the folder.

### Rehearse the demonstration

Show normal use, rejected input and repeated interaction. Explain one independent feature and one limitation. The institution's summative and final exam remain separate scheduled events.

## C. Guided program

Open [m21.html](../examples/basics/m21.html) in a browser. Keep its m21.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m21.js)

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
<title>EDP M21: Solo Mini-Capstone and Final Readiness</title>
<script src="m21.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Solo Mini-Capstone and Final Readiness</h1>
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
The starter displays Orders: 0. Total: ₱0. Add a valid order to demonstrate your chosen modification.
```

### Common mistake and repair

A screenshot without runnable files cannot demonstrate the implementation. Reopen the submitted folder and repeat the documented steps before submitting.

### Guided practice

Submit a solo project with source, README and evidence. Explain a personal change, identify the event path, show invalid input cannot corrupt state, and state a limitation. Use your instructor's announced due date and submission channel.

## D. Assessment and wrap-up

### Solo mini-capstone

Submit a solo project with source, README and evidence. Explain a personal change, identify the event path, show invalid input cannot corrupt state, and state a limitation. Use your instructor's announced due date and submission channel.



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
