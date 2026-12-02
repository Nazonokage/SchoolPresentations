# EDP Module 14: Arrays, Objects and Dynamic Page Content

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M14.html)

**Period:** Pre-final · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

Store records in an array and render them using createElement, textContent and DOM insertion. Add and remove list items.

### Learning targets

1. Explain data and display using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Data and display

The tasks array is the application data. The list elements display that data. A render function rebuilds the visible list from the current array so they stay consistent.

### Creating elements

createElement builds an element. Set textContent for user text, then append it. Do not insert user input as HTML merely to display a task title.

### Adding a record

A trimmed nonblank title becomes an object with an id. Push it into the array, clear the field and render. Keep an id stable when other rows are removed.

### Removing a record

This first version gives each remove button a small listener. filter returns an array without the selected id. Module 16 will move handling to a common parent through delegation.

## C. Guided program

Open [m14.html](../examples/basics/m14.html) in a browser. Keep its m14.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.

[Complete source](../examples/basics/m14.js)

```javascript
const form = document.querySelector("#task-form");
const input = document.querySelector("#title");
const list = document.querySelector("#tasks");
let tasks = [];
let nextId = 1;
function render() {
  list.replaceChildren();
  for (const task of tasks) {
    const row = document.createElement("li");
    const remove = document.createElement("button");
    row.append(document.createTextNode(task.title + " "));
    remove.textContent = "Remove";
    remove.type = "button";
    remove.addEventListener("click", () => {
      tasks = tasks.filter(item => item.id !== task.id);
      render();
    });
    row.append(remove);
    list.append(row);
  }
}
form.addEventListener("submit", event => {
  event.preventDefault();
  const title = input.value.trim();
  if (title === "") return;
  tasks.push({ id: nextId++, title });
  input.value = "";
  render();
});
```

### Complete HTML companion

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EDP M14: Arrays, Objects and Dynamic Page Content</title>
<script src="m14.js" defer>
</script>
<style>
body{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}button,input{font:inherit;margin:6px;padding:6px}.ready{color:#17633d}li{margin:12px 0}
</style>
</head>
<body>
<h1>Arrays, Objects and Dynamic Page Content</h1>
<form id="task-form">
<label>Task <input id="title">
</label>
<button type="submit">Add</button>
</form>
<ul id="tasks">
</ul>
</body>
</html>
```

### Expected behavior

```text
Adding Read and Practice displays two rows. Removing Read leaves Practice. A blank title adds nothing.
```

### Common mistake and repair

Removing a DOM row without changing its data lets it reappear on the next render. Update the array and render from that state.

### Guided practice

Build the list and demonstrate adding two records and removing one. Independently add a visible item count. Explain the array, stable id and render function.

## D. Assessment and wrap-up

### Coding activity

Build the list and demonstrate adding two records and removing one. Independently add a visible item count. Explain the array, stable id and render function.

Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
