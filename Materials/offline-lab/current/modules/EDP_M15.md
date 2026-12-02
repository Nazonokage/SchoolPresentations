# EDP Module 15: Scope, Shared State and Listener Cleanup

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M15.html)

**Period:** Pre-final · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

Explain state retained through outer scope. Recognize duplicate registrations, remove named listeners and use once for one-time reactions.

### Learning targets

1. Explain outer variables and handlers using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Outer variables and handlers

A handler can read and update variables from its surrounding lexical scope. Each click invokes the function again, but the outer count remains available. Declaring count inside the handler would restart it on each invocation.

### Duplicate registration

Register setup deliberately. The same target/type/function reference with the same capture value is not added repeatedly, but creating a new anonymous function on each setup creates distinct listeners.

### Removing a listener

removeEventListener needs the original function reference and matching capture setting. Writing a fresh function with the same body does not identify the earlier function.

### One-time reactions

The once option removes a listener after its first invocation. Use it when the behavior should occur once, rather than adding complicated counters only for cleanup.

## C. Guided program

Open [m15.html](../examples/basics/m15.html) in a browser. Keep its m15.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m15.js)

```javascript
const countButton = document.querySelector("#count");
const stopButton = document.querySelector("#stop");
const onceButton = document.querySelector("#once");
const message = document.querySelector("#message");
let count = 0;
function increase() {
  count += 1;
  message.textContent = `Count: ${count}`;
}
countButton.addEventListener("click", increase);
stopButton.addEventListener("click", () => {
  countButton.removeEventListener("click", increase);
});
onceButton.addEventListener("click", () => {
  message.textContent = "Welcome shown once";
}, { once: true });
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M15: Scope, Shared State and Listener Cleanup</title>
<script src="m15.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Scope, Shared State and Listener Cleanup</h1>
<button id="count" type="button">Count</button>
<button id="stop" type="button">Stop</button>
<button id="once" type="button">Welcome once</button>
<p id="message" aria-live="polite">Count: 0</p>
</body>
</html>
```

### Expected behavior

```text
Two Count activations display Count: 2. After Stop, Count no longer changes it. Welcome updates the message on its first activation only.
```

### Common mistake and repair

removeEventListener("click", () => increase()) does not remove the registered increase reference. Keep and pass the original reference.

### Guided practice

Trace which variables persist. Independently add a Start button that reattaches the named listener. Show stop/start behavior without duplicate increments.

## D. Assessment and wrap-up

### 10-item quiz

1. Where should count be declared to persist between clicks?
2. What reference is needed to remove increase?
3. What does once: true mean?
4. What is the count after two increments from zero?
5. What happens to Count clicks after Stop in the example?
6. Does registering the exact same listener reference repeatedly always add copies?
7. Why can repeated anonymous setup add duplicate behavior?
8. Does removing a listener reset the count variable?
9. What is the scope rule behind outer-state access?
10. How can a stopped listener be restarted?



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
