# EDP Module 13: Conditions and Validation Inside Handlers

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M13.html)

**Period:** Pre-final · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

Use conditions and early returns to reject blank, invalid or out-of-range input before changing state.

### Learning targets

1. Explain validation before mutation using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Validation before mutation

Read the input, validate it, and only then change application state. A message alone does not make an invalid update safe if the state changed earlier.

### Separate checks

Check trimmed blank text, numeric conversion and the allowed range. Number.isFinite rejects NaN and infinities. Number.isInteger can enforce whole quantities when the application requires them.

### Early returns

An early return ends the current handler after reporting a problem. It keeps the successful update below the guard conditions, making the sequence easier to follow.

### Useful feedback

Explain what the user can do next. Test one valid case and several boundary cases. TypeScript annotations would not remove the need to validate user-entered text.

## C. Guided program

Open [m13.html](../examples/basics/m13.html) in a browser. Keep its m13.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m13.js)

```javascript
const form = document.querySelector("#score-form");
const input = document.querySelector("#score");
const message = document.querySelector("#message");
let savedScore = null;
form.addEventListener("submit", event => {
  event.preventDefault();
  const text = input.value.trim();
  const score = Number(text);
  if (text === "" || !Number.isFinite(score) || score < 0 || score > 100) {
    message.textContent = "Enter a score from 0 to 100.";
    return;
  }
  savedScore = score;
  message.textContent = `Saved: ${savedScore}`;
});
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M13: Conditions and Validation Inside Handlers</title>
<script src="m13.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Conditions and Validation Inside Handlers</h1>
<form id="score-form" novalidate>
<label>Score <input id="score" type="text">
</label>
<button type="submit">Save</button>
</form>
<p id="message" aria-live="polite">No score saved.</p>
</body>
</html>
```

### Expected behavior

```text
Submitting 75 displays Saved: 75. Blank text, abc, -1 and 101 are rejected. A rejected submission leaves savedScore unchanged.
```

### Common mistake and repair

if (!score) wrongly rejects a valid zero. Check the specific invalid conditions instead of treating all falsy values as invalid.

### Guided practice

Predict the results for 0, 100 and 101. Independently require whole numbers. Explain why savedScore is assigned after validation.

## D. Assessment and wrap-up

### 10-item quiz

1. When should state change relative to validation?
2. Why trim input text?
3. What does an early return do?
4. Is 0 valid in the shown score range?
5. Is 101 valid?
6. What does Number("abc") produce?
7. Why is if (!score) unsuitable for this score rule?
8. Does a TypeScript number annotation validate text from a form?
9. How can the handler require whole numbers?
10. What should invalid input do to saved state?



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
