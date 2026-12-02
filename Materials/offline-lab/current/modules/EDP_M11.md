# EDP Module 11: Inputs, Forms and Submission Events

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M11.html)

**Period:** Midterm · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

Read input values, distinguish input/change/submit, prevent a form reload, and convert numeric text before displaying a result.

### Learning targets

1. Explain reading values using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Reading values

An input value is text even when the control has type="number". Convert it before arithmetic and check blank values separately. Number("") is zero, which may hide a blank field.

### Input and change

input usually responds while the value is being edited. change represents a committed change, with timing depending on the control. Use input for this live preview and submit for the finished calculation.

### Handling submission

Listen on the form, not only the submit button, so keyboard submission is included. preventDefault cancels the form's default submission action when the browser event is cancelable.

### Displaying a result

The handler reads current values, performs a small calculation, and uses textContent to display a result. Keep valid and invalid cases visible to the learner.

## C. Guided program

Open [m11.html](../examples/basics/m11.html) in a browser. Keep its m11.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m11.js)

```javascript
const form = document.querySelector("#order-form");
const quantity = document.querySelector("#quantity");
const message = document.querySelector("#message");
quantity.addEventListener("input", () => {
  message.textContent = `Quantity text: ${quantity.value}`;
});
form.addEventListener("submit", event => {
  event.preventDefault();
  const text = quantity.value.trim();
  const amount = Number(text);
  if (text === "" || !Number.isFinite(amount) || amount <= 0) {
    message.textContent = "Enter a positive quantity.";
    return;
  }
  message.textContent = `Total: ₱${amount * 25}`;
});
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M11: Inputs, Forms and Submission Events</title>
<script src="m11.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Inputs, Forms and Submission Events</h1>
<form id="order-form" novalidate>
<label>Quantity <input id="quantity" type="number">
</label>
<button type="submit">Calculate</button>
</form>
<p id="message" aria-live="polite">Enter a quantity.</p>
</body>
</html>
```

### Expected behavior

```text
Submitting quantity 3 displays Total: ₱75. A blank or nonpositive quantity displays Enter a positive quantity.
```

### Common mistake and repair

Using quantity.value + 25 concatenates text. Use Number for conversion, then check that the value is allowed.

### Guided practice

Trace input, submit and the conversion line. Try a blank field and zero. Explain why the handler belongs to the form.

## D. Assessment and wrap-up

### 10-item quiz

1. What type is an input value?
2. Which event suits a live typing preview?
3. Where should the submit listener be registered?
4. What is the total for quantity 3 at ₱25?
5. What does Number("") return?
6. What does preventDefault do here?
7. Why check blank text before conversion?
8. Why listen to submit instead of only a button click?
9. What should happen when quantity is zero?
10. Does preventDefault remove the listener?



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
