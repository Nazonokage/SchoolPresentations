# EDP Module 10: Events and Event Listeners

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M10.html)

**Period:** Midterm · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

Recognize events, handlers, listeners and event objects. Register a named function and trace a counter from click to state change to display.

### Learning targets

1. Explain an event signals an occurrence using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### An event signals an occurrence

A click is an event dispatched by the browser. The button is the event source. A handler is the function that reacts. Registering a listener connects a particular event type to that function.

### Passing a function

addEventListener("click", increase) passes a function reference. Writing increase() invokes it immediately. Initialization registers the reaction; a later click triggers the handler.

### State and rendering

The count variable stores state between clicks. The handler changes count, then writes its new value to the paragraph. The displayed text is a view of state, not a separate counter.

### The event object

The browser passes an event object to the handler. event.type identifies the occurrence. Later lessons inspect target, currentTarget and keyboard details.

## C. Guided program

Open [m10.html](../examples/basics/m10.html) in a browser. Keep its m10.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m10.js)

```javascript
const button = document.querySelector("#increase");
const message = document.querySelector("#message");
let count = 0;
function increase(event) {
  count += 1;
  message.textContent = `Count: ${count}`;
  console.log(event.type);
}
if (button !== null && message !== null) {
  button.addEventListener("click", increase);
}
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M10: Events and Event Listeners</title>
<script src="m10.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Events and Event Listeners</h1>
<button id="increase" type="button">Increase</button>
<p id="message" aria-live="polite">Count: 0</p>
</body>
</html>
```

### Expected behavior

```text
Initial display: Count: 0. Two clicks produce Count: 2. Each activation logs click.
```

### Common mistake and repair

Registering increase() instead of increase calls the function during setup and passes its return value instead of the intended listener.

### Guided practice

Build the counter. Independently add a reset button and handler. Show two increments, a reset, and another increment. Explain the variable storing the count and the line updating the page.

## D. Assessment and wrap-up

### Coding activity

Build the counter. Independently add a reset button and handler. Show two increments, a reset, and another increment. Explain the variable storing the count and the line updating the page.

Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
