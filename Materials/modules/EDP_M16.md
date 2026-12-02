# EDP Module 16: Event Flow, Bubbling and Delegation

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M16.html)

**Period:** Pre-final · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

Trace events through nested elements, distinguish default actions from propagation, and delegate dynamic button handling to a parent.

### Learning targets

1. Explain capture and bubbling using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Capture and bubbling

For events that bubble, listeners can observe the occurrence on ancestor elements. Capture travels toward the target; bubbling travels back through ancestors. This lesson primarily uses click bubbling.

### Delegation

Register one click listener on a stable parent. Inspect the originating target to find the relevant child button. The parent can then handle buttons added after registration.

### Nested content

A click can originate on a span inside a button. closest finds the nearest matching button rather than assuming target is itself the button. Confirm the match belongs to the intended parent.

### Different controls

preventDefault cancels a cancelable default action. stopPropagation limits further propagation. Neither means remove this listener. Use them only when that behavior is needed.

## C. Guided program

Open [m16.html](../examples/basics/m16.html) in a browser. Keep its m16.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m16.js)

```javascript
const list = document.querySelector("#items");
const add = document.querySelector("#add");
const message = document.querySelector("#message");
let nextId = 1;
add.addEventListener("click", () => {
  const row = document.createElement("li");
  const button = document.createElement("button");
  const label = document.createElement("span");
  button.type = "button";
  button.dataset.id = String(nextId++);
  label.textContent = "Remove item " + button.dataset.id;
  button.append(label);
  row.append(button);
  list.append(row);
});
list.addEventListener("click", event => {
  if (!(event.target instanceof Element)) return;
  const button = event.target.closest("button[data-id]");
  if (button === null || !list.contains(button)) return;
  message.textContent = `Removed: ${button.dataset.id}`;
  button.closest("li").remove();
});
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M16: Event Flow, Bubbling and Delegation</title>
<script src="m16.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Event Flow, Bubbling and Delegation</h1>
<button id="add" type="button">Add item</button>
<ul id="items">
</ul>
<p id="message" aria-live="polite">No removal yet.</p>
</body>
</html>
```

### Expected behavior

```text
Add two items. Clicking the nested text of item 1 removes only its row and displays Removed: 1. The parent listener also handles later-added items.
```

### Common mistake and repair

Using event.target.dataset.id directly fails when the target is a nested span. Find the owning button before reading its dataset.

### Guided practice

Build the delegated list. Add a row after setup, click its nested span and verify only that row disappears. Explain target versus currentTarget and independently add a second button action.

## D. Assessment and wrap-up

### Coding activity

Build the delegated list. Add a row after setup, click its nested span and verify only that row disappears. Explain target versus currentTarget and independently add a second button action.

Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
