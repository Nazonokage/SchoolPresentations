# EDP Module 20: Applied Knowledge and Project Explanation

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M20.html)

**Period:** Finals · **Meeting:** 60–90 minutes · **Assessment:** 20 applied questions and two essays

## A. Lesson preview

Apply basic concepts to project scenarios. Trace a handler and use questions and short essays to prepare an explanation of personal code.

### Learning targets

1. Explain explain your own program using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Explain your own program

Choose one interaction and identify the source, handler, input, validation, state and visible result. Point to actual code rather than listing definitions only.

### Use observable evidence

Show a valid case, an invalid case and a repeated action. Explain what changed and what remained unchanged after rejection.

### Discuss choices and limitations

Explain why a function, array or listener is suitable. State whether data survives reload. Basic projects do not require servers, databases or advanced messaging.

### Prepare an independent change

Show one feature you added and how it works. Be ready to change a value or rule during discussion and predict the effect.

## C. Guided program

Open [m20.html](../examples/basics/m20.html) in a browser. Keep its m20.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m20.js)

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
<title>EDP M20: Applied Knowledge and Project Explanation</title>
<script src="m20.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Applied Knowledge and Project Explanation</h1>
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
Use the M18 order application: quantities 2 and 1 produce two orders totaling ₱75.
```

### Common mistake and repair

Memorizing event vocabulary is not enough to explain a program. Connect each term to a specific handler, state variable or output.

### Guided practice

Answer the 20 applied questions. Write two short essays: (1) Trace one personal feature from input to output. (2) Explain one bug or invalid-input case and how you verified the fix. Each essay needs a concrete example from your code.

## D. Assessment and wrap-up

### 20 applied questions and two essays

1. Trace one valid form submission from input to output.
2. Why does the reference use let for orders and const for form?
3. How do you distinguish a string from a number?
4. What calculation produces the order total?
5. Where does a handler use control structures?
6. Why return a calculated value?
7. How is an array different from one order object?
8. What does TypeScript add to this familiar JavaScript?
9. Does successful tsx execution prove a type check passed?
10. Why check a DOM selection for null?
11. Why pass handler rather than handler() during setup?
12. What is the event object used for?
13. How do target and currentTarget differ?
14. What does preventDefault do for the order form?
15. Why validate before pushing an order?
16. Why render after changing the array?
17. How do you remove a named listener?
18. How does delegation handle future list buttons?
19. Why might a timer callback run late?
20. What limitation does an in-memory project have?

Answer the 20 applied questions. Write two short essays: (1) Trace one personal feature from input to output. (2) Explain one bug or invalid-input case and how you verified the fix. Each essay needs a concrete example from your code.



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
