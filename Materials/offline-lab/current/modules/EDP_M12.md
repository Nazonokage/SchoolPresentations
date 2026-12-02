# EDP Module 12: Event Objects, Keyboard and Mouse Events

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M12.html)

**Period:** Pre-final · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

Inspect event type, target, currentTarget, key and mouse coordinates using small keyboard and pointer interactions.

### Learning targets

1. Explain event-specific details using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Event-specific details

The event object describes the occurrence. Different event interfaces have different properties. A keyboard event supplies key; a basic Event does not promise keyboard or mouse details.

### Keyboard input

keydown reports a key press. event.key represents the interpreted key, such as Enter or a letter. Keep keyboard behavior appropriate to the focused input rather than intercepting every page key.

### Source and listener owner

target identifies the origin of the event. currentTarget identifies the element whose listener is currently executing. Clicking a nested label can make these different.

### Mouse coordinates

Mouse events expose clientX and clientY relative to the viewport. The values vary with the click position. Do not invent a universal coordinate output.

## C. Guided program

Open [m12.html](../examples/basics/m12.html) in a browser. Keep its m12.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m12.js)

```javascript
const input = document.querySelector("#key-input");
const button = document.querySelector("#inspect");
const message = document.querySelector("#message");
input.addEventListener("keydown", event => {
  message.textContent = `Key: ${event.key}`;
});
button.addEventListener("click", event => {
  message.textContent = `Target: ${event.target.id}; listener: ${event.currentTarget.id}`;
  console.log(event.type, event.clientX, event.clientY);
});
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M12: Event Objects, Keyboard and Mouse Events</title>
<script src="m12.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Event Objects, Keyboard and Mouse Events</h1>
<label>Try a key <input id="key-input">
</label>
<button id="inspect" type="button">
<span id="label">Inspect click</span>
</button>
<p id="message" aria-live="polite">Try the controls.</p>
</body>
</html>
```

### Expected behavior

```text
Pressing Enter in the input displays Key: Enter. Clicking the nested label displays Target: label; listener: inspect. Coordinates depend on the click.
```

### Common mistake and repair

Reading event.key from every event produces undefined for events that have no keyboard key. Inspect the event type and use the appropriate interface.

### Guided practice

Build a key inspector and nested-button inspector. Independently display event.type. Test a letter, Enter and a click on the label. Explain target versus currentTarget.

## D. Assessment and wrap-up

### Coding activity

Build a key inspector and nested-button inspector. Independently display event.type. Test a letter, Enter and a click on the label. Explain target versus currentTarget.

Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
