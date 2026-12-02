# EDP Module 09: HTML and DOM Basics

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M09.html)

**Period:** Midterm · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

Link JavaScript to HTML, select elements, check missing selections, and change page text, values and classes.

### Learning targets

1. Explain the browser document using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### The browser document

HTML provides the structure. The browser represents that structure as the DOM. Node console programs do not automatically have document or HTML elements.

### Loading the script

The example links an external script using defer. It runs after HTML parsing, so the elements can be selected. Keep the HTML file and its JavaScript companion together.

### Selecting an element

querySelector returns the first match or null. A # selector matches an id and a . selector matches a class. Check a possibly missing selection before using it.

### Updating the page

textContent sets plain text. An input uses value for its current text. classList.add and classList.remove change classes; CSS determines how those classes look.

## C. Guided program

Open [m09.html](../examples/basics/m09.html) in a browser. Keep its m09.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m09.js)

```javascript
const heading = document.querySelector("#heading");
const message = document.querySelector("#message");
if (heading !== null && message !== null) {
  heading.textContent = "JavaScript is connected";
  message.textContent = "The DOM update worked.";
  message.classList.add("ready");
} else {
  console.error("Check the HTML ids.");
}
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M09: HTML and DOM Basics</title>
<script src="m09.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>HTML and DOM Basics</h1>
<h1 id="heading">Before JavaScript</h1>
<p id="message">Waiting.</p>
</body>
</html>
```

### Expected behavior

```text
Heading: JavaScript is connected. Paragraph: The DOM update worked. The paragraph has the ready class.
```

### Common mistake and repair

A script that runs before its elements exist may select null. Check the selector and loading order rather than assuming the DOM is broken.

### Guided practice

Create a page with a heading and paragraph. Update both through JavaScript, then add a class. Independently change the text. Misspell a selector and explain the missing-element path.

## D. Assessment and wrap-up

### 10-item quiz

1. What does DOM mean?
2. Where is document available for this lesson?
3. What does #message select?
4. What does querySelector return when nothing matches?
5. Which property sets plain text?
6. Which attribute makes this external script wait until HTML parsing finishes?
7. Why might document be undefined in a Node console file?
8. Which property reads an input field's current text?
9. What does classList.add("ready") do?
10. How should missing-element access be prevented?



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
