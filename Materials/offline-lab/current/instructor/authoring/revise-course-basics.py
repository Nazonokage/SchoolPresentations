"""Approved 21-module beginner sequence. Keep content, decks and examples aligned."""
from pathlib import Path
import shutil, json, re, html

ROOT=Path(__file__).resolve().parents[2]
ARCHIVE=ROOT/'research/archive/course-before-basics-2026-11-24'
if not ARCHIVE.exists():
    ARCHIVE.mkdir(parents=True)
    for folder in ['modules','presentations','instructor','offline-lab']:
        for src in (ROOT/folder).glob('*'):
            if src.is_file():
                dst=ARCHIVE/folder/src.name; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dst)
    for name in ['README.md','EDP_compiled contents.md','EDP_updated.zip','RESEARCH_PLAN.md']:
        shutil.copy2(ROOT/name,ARCHIVE/name)

def write(rel,text):
    p=ROOT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.strip()+'\n',encoding='utf-8')

records=[]
def add(n,title,description,topics,code,output,practice,mistake,qa=None,fixture=None,ext='js'):
    records.append(dict(n=n,title=title,description=description,topics=topics,code=code.strip(),output=output,
        practice=practice,mistake=mistake,qa=qa or [],fixture=fixture,ext=ext))

add(6,'Getting Started with TypeScript',
'Set up TypeScript using the installed Node.js runtime. Understand the compiler, tsx, tsconfig.json, and the difference between checking, running and compiling.',[
('JavaScript first','Start with a function you already understand. TypeScript adds a way to describe its expected inputs and output. The calculation still uses ordinary JavaScript operators.'),
('The practice folder','Node.js is installed on all lab PCs. In a new folder run npm init -y, then npm install -D typescript tsx @types/node. Initial installation needs internet or a prepared cache. Keep the lockfile for reproducible setup.'),
('Checking and running','Run npx tsc --noEmit to check the configured project. Run npx tsx m06.ts for quick practice. tsx transforms and runs code without full type checking. Run npx tsc to emit JavaScript and node dist/m06.js to execute it.'),
('The project configuration','Use the supplied tsconfig.json with strict enabled and a dist output folder. Run commands in the project folder without adding input filenames to the tsc project command. A successful run does not prove the types are correct.')],
'''function total6(price: number, quantity: number): number {
  return price * quantity;
}
console.log("Total:", total6(25, 3));''',
'Total: 75','Set up the practice folder, check this file, run it, and compile it. Independently add a typed calculateChange function. Introduce one wrong argument type, observe the checker message, then repair it.',
'Typing annotations into a .js file or an ordinary HTML script causes syntax problems. Keep TypeScript in .ts source files and load emitted .js files in HTML.',ext='ts')

add(7,'TypeScript Types and Functions',
'Use inference and annotations for primitive values. Add parameter and return types to familiar functions and repair compiler errors.',[
('Inference','A variable initialized with a number can be inferred as number. An annotation makes an expected type explicit. Use lowercase string, number and boolean for primitive values.'),
('Typed parameters','Parameters describe the values a function expects. A number parameter does not automatically convert a string such as "25". Convert user input deliberately before calling the function.'),
('Return types','A : number annotation describes a numeric return value. A function used only for printing can have a void return type. Return and console.log still serve different purposes.'),
('Reading an error','Find the source file and line in the compiler message, identify the expected and actual types, then change the input or the design. Avoid adding any merely to silence a mistake.')],
'''let learner7: string = "Alex";
let completed7 = 1;
const ready7: boolean = true;
function double7(value: number): number {
  return value * 2;
}
function greet7(name: string): void {
  console.log(`Hello, ${name}`);
}
greet7(learner7);
console.log(double7(completed7), ready7);''',
'Hello, Alex\n2 true','Add a typed affordability function that accepts budget and total and returns a Boolean. Predict the checker result for passing "100" instead of 100.',
'A function with a block body can accidentally omit return. The checker helps when an explicit return type requires a value.',[
('What type is inferred for let count = 1?','number.'),('Which annotation represents text?','string.'),('What does a : boolean return annotation describe?','A Boolean return value.'),('What does double7(3) return?','6.'),('Does a number annotation convert "3" to 3?','No.'),('Which return type suits a function used only for printing?','void.'),('Why is completed7 = "two" a type error?','The variable was inferred as number.'),('Does tsx replace a full type check?','No; run tsc --noEmit separately.'),('How can a function declare that it returns a number?','Add : number after the parameter list.'),('What should you inspect first in a compiler error?','The source file, line, expected type and actual value/type.')],ext='ts')

add(8,'TypeScript Arrays, Objects and Narrowing',
'Describe arrays, tuples and object shapes. Introduce optional properties, union types and narrowing, then return an updated copy of a task.',[
('Arrays and tuples','string[] describes an array of strings. A tuple such as [string, number] describes expected positions. These are compile-time descriptions; an array does not become frozen at runtime.'),
('Object shapes','An interface or type alias can describe the properties of an object. A question mark marks an optional property. Reading an optional done property may produce undefined.'),
('Union types and narrowing','A string | number union allows either type. Test typeof before using methods that belong to just one of them. The runtime condition remains in emitted JavaScript.'),
('Returning an updated copy','Object spread copies this task before changing done. Negating an omitted done value produces true. This is a shallow copy, which is enough for these primitive properties.')],
'''interface Task8 {
  id: number;
  title: string;
  done?: boolean;
}
const topics8: string[] = ["Types", "Functions"];
const score8: [string, number] = ["Quiz", 95];
const first8: Task8 = { id: 1, title: "Practice" };
function toggle8(task: Task8): Task8 {
  return { ...task, done: !task.done };
}
function label8(id: string | number): string {
  return typeof id === "string" ? id.toUpperCase() : id.toFixed(0);
}
const changed8 = toggle8(first8);
console.log(topics8.length, score8[1]);
console.log(first8.done === undefined, changed8.done);
console.log(label8("task-1"), label8(42));''',
'2 95\ntrue true\nTASK-1 42','Create a Task interface and a toggleTask function. Toggle twice, show that the original object is unchanged, and independently add an optional category property. Explain a union-type check.',
'An interface describes expected data; it does not validate arbitrary external input at runtime. An optional property is not guaranteed to be present.',ext='ts')

add(9,'HTML and DOM Basics',
'Link JavaScript to HTML, select elements, check missing selections, and change page text, values and classes.',[
('The browser document','HTML provides the structure. The browser represents that structure as the DOM. Node console programs do not automatically have document or HTML elements.'),
('Loading the script','The example links an external script using defer. It runs after HTML parsing, so the elements can be selected. Keep the HTML file and its JavaScript companion together.'),
('Selecting an element','querySelector returns the first match or null. A # selector matches an id and a . selector matches a class. Check a possibly missing selection before using it.'),
('Updating the page','textContent sets plain text. An input uses value for its current text. classList.add and classList.remove change classes; CSS determines how those classes look.')],
'''const heading = document.querySelector("#heading");
const message = document.querySelector("#message");
if (heading !== null && message !== null) {
  heading.textContent = "JavaScript is connected";
  message.textContent = "The DOM update worked.";
  message.classList.add("ready");
} else {
  console.error("Check the HTML ids.");
}''',
'Heading: JavaScript is connected. Paragraph: The DOM update worked. The paragraph has the ready class.',
'Create a page with a heading and paragraph. Update both through JavaScript, then add a class. Independently change the text. Misspell a selector and explain the missing-element path.',
'A script that runs before its elements exist may select null. Check the selector and loading order rather than assuming the DOM is broken.',[
('What does DOM mean?','Document Object Model.'),('Where is document available for this lesson?','Inside the browser page.'),('What does #message select?','An element with id="message".'),('What does querySelector return when nothing matches?','null.'),('Which property sets plain text?','textContent.'),('Which attribute makes this external script wait until HTML parsing finishes?','defer.'),('Why might document be undefined in a Node console file?','Node does not provide a browser DOM by default.'),('Which property reads an input field\'s current text?','value.'),('What does classList.add("ready") do?','Adds the ready class; CSS controls its appearance.'),('How should missing-element access be prevented?','Check the selection for null and verify the selector/loading order.')],
fixture='<h1 id="heading">Before JavaScript</h1><p id="message">Waiting.</p>')

add(10,'Events and Event Listeners',
'Recognize events, handlers, listeners and event objects. Register a named function and trace a counter from click to state change to display.',[
('An event signals an occurrence','A click is an event dispatched by the browser. The button is the event source. A handler is the function that reacts. Registering a listener connects a particular event type to that function.'),
('Passing a function','addEventListener("click", increase) passes a function reference. Writing increase() invokes it immediately. Initialization registers the reaction; a later click triggers the handler.'),
('State and rendering','The count variable stores state between clicks. The handler changes count, then writes its new value to the paragraph. The displayed text is a view of state, not a separate counter.'),
('The event object','The browser passes an event object to the handler. event.type identifies the occurrence. Later lessons inspect target, currentTarget and keyboard details.')],
'''const button = document.querySelector("#increase");
const message = document.querySelector("#message");
let count = 0;
function increase(event) {
  count += 1;
  message.textContent = `Count: ${count}`;
  console.log(event.type);
}
if (button !== null && message !== null) {
  button.addEventListener("click", increase);
}''',
'Initial display: Count: 0. Two clicks produce Count: 2. Each activation logs click.',
'Build the counter. Independently add a reset button and handler. Show two increments, a reset, and another increment. Explain the variable storing the count and the line updating the page.',
'Registering increase() instead of increase calls the function during setup and passes its return value instead of the intended listener.',
fixture='<button id="increase" type="button">Increase</button><p id="message" aria-live="polite">Count: 0</p>')

add(11,'Inputs, Forms and Submission Events',
'Read input values, distinguish input/change/submit, prevent a form reload, and convert numeric text before displaying a result.',[
('Reading values','An input value is text even when the control has type="number". Convert it before arithmetic and check blank values separately. Number("") is zero, which may hide a blank field.'),
('Input and change','input usually responds while the value is being edited. change represents a committed change, with timing depending on the control. Use input for this live preview and submit for the finished calculation.'),
('Handling submission','Listen on the form, not only the submit button, so keyboard submission is included. preventDefault cancels the form\'s default submission action when the browser event is cancelable.'),
('Displaying a result','The handler reads current values, performs a small calculation, and uses textContent to display a result. Keep valid and invalid cases visible to the learner.')],
'''const form = document.querySelector("#order-form");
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
});''',
'Submitting quantity 3 displays Total: ₱75. A blank or nonpositive quantity displays Enter a positive quantity.',
'Trace input, submit and the conversion line. Try a blank field and zero. Explain why the handler belongs to the form.',
'Using quantity.value + 25 concatenates text. Use Number for conversion, then check that the value is allowed.',[
('What type is an input value?','string.'),('Which event suits a live typing preview?','input.'),('Where should the submit listener be registered?','On the form.'),('What is the total for quantity 3 at ₱25?','75.'),('What does Number("") return?','0.'),('What does preventDefault do here?','Cancels the default form submission/reload action.'),('Why check blank text before conversion?','Blank text becomes zero and could otherwise look like supplied input.'),('Why listen to submit instead of only a button click?','It also handles form submission through the keyboard.'),('What should happen when quantity is zero?','Reject it with a useful message in this example.'),('Does preventDefault remove the listener?','No.')],
fixture='<form id="order-form" novalidate><label>Quantity <input id="quantity" type="number"></label><button type="submit">Calculate</button></form><p id="message" aria-live="polite">Enter a quantity.</p>')

add(12,'Event Objects, Keyboard and Mouse Events',
'Inspect event type, target, currentTarget, key and mouse coordinates using small keyboard and pointer interactions.',[
('Event-specific details','The event object describes the occurrence. Different event interfaces have different properties. A keyboard event supplies key; a basic Event does not promise keyboard or mouse details.'),
('Keyboard input','keydown reports a key press. event.key represents the interpreted key, such as Enter or a letter. Keep keyboard behavior appropriate to the focused input rather than intercepting every page key.'),
('Source and listener owner','target identifies the origin of the event. currentTarget identifies the element whose listener is currently executing. Clicking a nested label can make these different.'),
('Mouse coordinates','Mouse events expose clientX and clientY relative to the viewport. The values vary with the click position. Do not invent a universal coordinate output.')],
'''const input = document.querySelector("#key-input");
const button = document.querySelector("#inspect");
const message = document.querySelector("#message");
input.addEventListener("keydown", event => {
  message.textContent = `Key: ${event.key}`;
});
button.addEventListener("click", event => {
  message.textContent = `Target: ${event.target.id}; listener: ${event.currentTarget.id}`;
  console.log(event.type, event.clientX, event.clientY);
});''',
'Pressing Enter in the input displays Key: Enter. Clicking the nested label displays Target: label; listener: inspect. Coordinates depend on the click.',
'Build a key inspector and nested-button inspector. Independently display event.type. Test a letter, Enter and a click on the label. Explain target versus currentTarget.',
'Reading event.key from every event produces undefined for events that have no keyboard key. Inspect the event type and use the appropriate interface.',
fixture='<label>Try a key <input id="key-input"></label><button id="inspect" type="button"><span id="label">Inspect click</span></button><p id="message" aria-live="polite">Try the controls.</p>')

add(13,'Conditions and Validation Inside Handlers',
'Use conditions and early returns to reject blank, invalid or out-of-range input before changing state.',[
('Validation before mutation','Read the input, validate it, and only then change application state. A message alone does not make an invalid update safe if the state changed earlier.'),
('Separate checks','Check trimmed blank text, numeric conversion and the allowed range. Number.isFinite rejects NaN and infinities. Number.isInteger can enforce whole quantities when the application requires them.'),
('Early returns','An early return ends the current handler after reporting a problem. It keeps the successful update below the guard conditions, making the sequence easier to follow.'),
('Useful feedback','Explain what the user can do next. Test one valid case and several boundary cases. TypeScript annotations would not remove the need to validate user-entered text.')],
'''const form = document.querySelector("#score-form");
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
});''',
'Submitting 75 displays Saved: 75. Blank text, abc, -1 and 101 are rejected. A rejected submission leaves savedScore unchanged.',
'Predict the results for 0, 100 and 101. Independently require whole numbers. Explain why savedScore is assigned after validation.',
'if (!score) wrongly rejects a valid zero. Check the specific invalid conditions instead of treating all falsy values as invalid.',[
('When should state change relative to validation?','After validation succeeds.'),('Why trim input text?','To recognize whitespace-only input as blank.'),('What does an early return do?','Ends the current handler invocation.'),('Is 0 valid in the shown score range?','Yes.'),('Is 101 valid?','No.'),('What does Number("abc") produce?','NaN.'),('Why is if (!score) unsuitable for this score rule?','It also rejects valid zero.'),('Does a TypeScript number annotation validate text from a form?','No.'),('How can the handler require whole numbers?','Use Number.isInteger along with the other checks.'),('What should invalid input do to saved state?','Leave it unchanged.')],
fixture='<form id="score-form" novalidate><label>Score <input id="score" type="text"></label><button type="submit">Save</button></form><p id="message" aria-live="polite">No score saved.</p>')

add(14,'Arrays, Objects and Dynamic Page Content',
'Store records in an array and render them using createElement, textContent and DOM insertion. Add and remove list items.',[
('Data and display','The tasks array is the application data. The list elements display that data. A render function rebuilds the visible list from the current array so they stay consistent.'),
('Creating elements','createElement builds an element. Set textContent for user text, then append it. Do not insert user input as HTML merely to display a task title.'),
('Adding a record','A trimmed nonblank title becomes an object with an id. Push it into the array, clear the field and render. Keep an id stable when other rows are removed.'),
('Removing a record','This first version gives each remove button a small listener. filter returns an array without the selected id. Module 16 will move handling to a common parent through delegation.')],
'''const form = document.querySelector("#task-form");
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
});''',
'Adding Read and Practice displays two rows. Removing Read leaves Practice. A blank title adds nothing.',
'Build the list and demonstrate adding two records and removing one. Independently add a visible item count. Explain the array, stable id and render function.',
'Removing a DOM row without changing its data lets it reappear on the next render. Update the array and render from that state.',
fixture='<form id="task-form"><label>Task <input id="title"></label><button type="submit">Add</button></form><ul id="tasks"></ul>')

add(15,'Scope, Shared State and Listener Cleanup',
'Explain state retained through outer scope. Recognize duplicate registrations, remove named listeners and use once for one-time reactions.',[
('Outer variables and handlers','A handler can read and update variables from its surrounding lexical scope. Each click invokes the function again, but the outer count remains available. Declaring count inside the handler would restart it on each invocation.'),
('Duplicate registration','Register setup deliberately. The same target/type/function reference with the same capture value is not added repeatedly, but creating a new anonymous function on each setup creates distinct listeners.'),
('Removing a listener','removeEventListener needs the original function reference and matching capture setting. Writing a fresh function with the same body does not identify the earlier function.'),
('One-time reactions','The once option removes a listener after its first invocation. Use it when the behavior should occur once, rather than adding complicated counters only for cleanup.')],
'''const countButton = document.querySelector("#count");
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
}, { once: true });''',
'Two Count activations display Count: 2. After Stop, Count no longer changes it. Welcome updates the message on its first activation only.',
'Trace which variables persist. Independently add a Start button that reattaches the named listener. Show stop/start behavior without duplicate increments.',
'removeEventListener("click", () => increase()) does not remove the registered increase reference. Keep and pass the original reference.',[
('Where should count be declared to persist between clicks?','In the enclosing scope rather than reset inside the handler.'),('What reference is needed to remove increase?','The same increase function reference.'),('What does once: true mean?','Remove the listener after its first invocation.'),('What is the count after two increments from zero?','2.'),('What happens to Count clicks after Stop in the example?','They no longer invoke increase.'),('Does registering the exact same listener reference repeatedly always add copies?','No, identical type/callback/capture registrations on that target are not duplicated.'),('Why can repeated anonymous setup add duplicate behavior?','Each newly created function is a different reference.'),('Does removing a listener reset the count variable?','No.'),('What is the scope rule behind outer-state access?','Lexical scope.'),('How can a stopped listener be restarted?','Register the original function again.')],
fixture='<button id="count" type="button">Count</button><button id="stop" type="button">Stop</button><button id="once" type="button">Welcome once</button><p id="message" aria-live="polite">Count: 0</p>')

add(16,'Event Flow, Bubbling and Delegation',
'Trace events through nested elements, distinguish default actions from propagation, and delegate dynamic button handling to a parent.',[
('Capture and bubbling','For events that bubble, listeners can observe the occurrence on ancestor elements. Capture travels toward the target; bubbling travels back through ancestors. This lesson primarily uses click bubbling.'),
('Delegation','Register one click listener on a stable parent. Inspect the originating target to find the relevant child button. The parent can then handle buttons added after registration.'),
('Nested content','A click can originate on a span inside a button. closest finds the nearest matching button rather than assuming target is itself the button. Confirm the match belongs to the intended parent.'),
('Different controls','preventDefault cancels a cancelable default action. stopPropagation limits further propagation. Neither means remove this listener. Use them only when that behavior is needed.')],
'''const list = document.querySelector("#items");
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
});''',
'Add two items. Clicking the nested text of item 1 removes only its row and displays Removed: 1. The parent listener also handles later-added items.',
'Build the delegated list. Add a row after setup, click its nested span and verify only that row disappears. Explain target versus currentTarget and independently add a second button action.',
'Using event.target.dataset.id directly fails when the target is a nested span. Find the owning button before reading its dataset.',
fixture='<button id="add" type="button">Add item</button><ul id="items"></ul><p id="message" aria-live="polite">No removal yet.</p>')

add(17,'The Event Loop and Basic Timers',
'Understand synchronous work and queued callbacks. Use timers and cancellation, and trace simple output without advanced async architecture.',[
('Synchronous execution','Ordinary statements execute in order. The call stack tracks active function calls. The host coordinates later work; an eligible queued task does not interrupt the current synchronous code.'),
('The event loop model','After current work finishes, queued work can be selected. Browsers also process microtasks and have rendering opportunities. This beginner model is not a claim that all callbacks use one universal FIFO queue.'),
('Timeout and interval','setTimeout schedules one callback after at least the requested delay, subject to host scheduling. setInterval requests recurring callbacks. A delay is not an exact deadline or a pause of the whole program.'),
('Cancellation and responsiveness','Save the timer handle and pass it to clearTimeout or clearInterval. Cancellation cannot undo completed work. A long synchronous loop blocks responsiveness; a timer does not turn CPU work into parallel execution.')],
'''console.log("A: start");
const cancelled = setTimeout(() => {
  console.log("This should not appear");
}, 50);
clearTimeout(cancelled);
setTimeout(() => {
  console.log("B: timer callback");
}, 20);
console.log("C: end");''',
'A: start\nC: end\nB: timer callback','Predict the output before running. Change the delay to zero and explain why the timer still follows the synchronous messages. Then demonstrate cancellation. Optionally build a small interval counter and stop it after three updates.',
'A zero-delay timer does not interrupt currently executing code. A busy loop used as a delay can freeze the interface.',[
('What does the call stack track?','Active function calls.'),('Does setTimeout pause the whole program?','No.'),('What unit is the timeout delay in?','Milliseconds.'),('What is the shown output order?','A, C, B.'),('Does changing the shown delay to zero put B before C?','No.'),('What happens to the cancelled timer\'s message?','It does not run in this example.'),('Which function cancels a pending timeout?','clearTimeout with its handle.'),('Which function cancels an interval?','clearInterval with its handle.'),('Is the timer delay an exact execution guarantee?','No.'),('Why does a long synchronous loop harm responsiveness?','It occupies the thread so queued handlers and rendering cannot proceed normally.')])

PROJECT='''const form = document.querySelector("#order-form");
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
render();'''
PROJECT_HTML='<form id="order-form" novalidate><label>Quantity <input id="quantity" type="text"></label><button type="submit">Add order</button></form><ul id="orders"></ul><p id="message" aria-live="polite"></p>'
add(18,'Building a Small Event-Driven Application',
'Combine functions, validation, arrays, DOM updates and listeners. Separate calculation, state changes and rendering in one manageable application.',[
('A manageable feature','The reference application accepts order quantities at a fixed unit price. It stores valid orders in memory, displays rows and calculates a total. Reloading resets the data; persistence is not required.'),
('The event path','A form submission starts the handler. It reads text, validates a positive whole quantity, updates the array and calls render. Invalid input returns before changing the array.'),
('Separate responsibilities','total calculates a number from current state. render displays the current records. The submit handler coordinates input and updates. Explain these responsibilities before adding another feature.'),
('Independent implementation','Add one feature you can explain, such as a reset button, removable order or adjustable price. Show success, invalid input and a repeated interaction. A small correct application is enough.')],
PROJECT,'Submit 2 then 1: two rows, Orders: 2. Total: ₱75. Invalid input adds no row.',
'Build the reference application, independently add one feature, and document how to run it. Demonstrate a valid submission, rejected input and repeated submissions. Explain the state and render path.',
'Updating only the paragraph without updating the orders array makes the next render restore the old data. Change state deliberately, then render.',fixture=PROJECT_HTML)

add(19,'Fundamentals Review and Debugging Practice',
'Review JavaScript, TypeScript basics, DOM operations and handlers. Repair common mistakes using small reproducible cases.',[
('Read the failure','Reproduce one error at a time. Read console messages, inspect the current input and identify the responsible function. Avoid changing unrelated lines until the cause is understood.'),
('Common JavaScript mistakes','Look for string arithmetic, assignment inside conditions, missing return statements and variables reset inside handlers. Use a tiny input with a known expected output.'),
('Common DOM mistakes','Inspect selector spelling, script loading order, null selections and repeated listener setup. Check the data array as well as the visible rows.'),
('Prove the repair','Repeat the failing case, a successful case and one boundary case. Explain the repaired line. Type-check a TypeScript file separately from running it.')],
'''function calculateTotal(price, quantity) {
  return price * quantity;
}
function calculateChange(budget, total) {
  return budget - total;
}
const quantityText = "3";
const quantity = Number(quantityText);
const total = calculateTotal(25, quantity);
console.log("Total:", total);
console.log("Change:", calculateChange(100, total));''',
'Total: 75\nChange: 25','Explain the correct program, then deliberately remove a return and observe the failure. Repair it and show success again. Rehearse one missing-selector and one invalid-input diagnosis using the earlier pages.',
'A program can finish without an exception and still calculate the wrong result. Compare actual output with a known expected value.',[
('What type does an input value have?','string.'),('Which declaration suits a changing counter?','let.'),('What is the first array index?','0.'),('What is calculateTotal(25, 3)?','75.'),('What is calculateChange(100, 75)?','25.'),('What is "3" + 1?','"31".'),('What does a missing return commonly produce?','undefined.'),('What does a failed querySelector produce?','null.'),('How can you check TypeScript without emitting JavaScript?','Run npx tsc --noEmit in the configured project.'),('What evidence should follow a bug repair?','Repeat the failing case and show successful and boundary behavior with an explanation.')])

DEFENSE=[
('Trace one valid form submission from input to output.','Read text, validate, update state, then render.'),
('Why does the reference use let for orders and const for form?','orders may be reassigned; the form binding is not reassigned.'),
('How do you distinguish a string from a number?','Inspect the value and typeof; convert numeric text deliberately.'),
('What calculation produces the order total?','Sum quantity * unit price for the stored orders.'),
('Where does a handler use control structures?','For validation, decisions and loops over records.'),
('Why return a calculated value?','The caller can reuse it instead of coupling calculation to display.'),
('How is an array different from one order object?','The array stores multiple records; an object stores one record\'s properties.'),
('What does TypeScript add to this familiar JavaScript?','Static descriptions and checks of expected types.'),
('Does successful tsx execution prove a type check passed?','No.'),
('Why check a DOM selection for null?','The matching element may not exist.'),
('Why pass handler rather than handler() during setup?','Registration needs a function reference, not the result of calling it now.'),
('What is the event object used for?','Details about the occurrence, such as source or key.'),
('How do target and currentTarget differ?','Originating target versus element whose listener is running.'),
('What does preventDefault do for the order form?','Cancels the default submission action.'),
('Why validate before pushing an order?','Invalid input should not enter the stored state.'),
('Why render after changing the array?','To make the display reflect the new state.'),
('How do you remove a named listener?','Pass its original reference with the matching event type and capture setting.'),
('How does delegation handle future list buttons?','The stable parent receives bubbling clicks and locates the relevant child.'),
('Why might a timer callback run late?','Current work and host scheduling can delay it.'),
('What limitation does an in-memory project have?','Its data resets on reload or process restart unless persistence is added.')]
add(20,'Applied Knowledge and Project Explanation',
'Apply basic concepts to project scenarios. Trace a handler and use questions and short essays to prepare an explanation of personal code.',[
('Explain your own program','Choose one interaction and identify the source, handler, input, validation, state and visible result. Point to actual code rather than listing definitions only.'),
('Use observable evidence','Show a valid case, an invalid case and a repeated action. Explain what changed and what remained unchanged after rejection.'),
('Discuss choices and limitations','Explain why a function, array or listener is suitable. State whether data survives reload. Basic projects do not require servers, databases or advanced messaging.'),
('Prepare an independent change','Show one feature you added and how it works. Be ready to change a value or rule during discussion and predict the effect.')],
PROJECT,'Use the M18 order application: quantities 2 and 1 produce two orders totaling ₱75.',
'Answer the 20 applied questions. Write two short essays: (1) Trace one personal feature from input to output. (2) Explain one bug or invalid-input case and how you verified the fix. Each essay needs a concrete example from your code.',
'Memorizing event vocabulary is not enough to explain a program. Connect each term to a specific handler, state variable or output.',qa=DEFENSE,fixture=PROJECT_HTML)

add(21,'Solo Mini-Capstone and Final Readiness',
'Complete a small project and prepare runnable files, setup instructions, success/failure demonstrations and an explanation of an independent modification.',[
('Choose a small project','Choose a task list, order calculator, quiz interface, grade checker, attendance list, expense list, signup form, countdown, stock counter or keyboard practice page. Keep the core behavior small enough to explain.'),
('Minimum behavior','Use HTML controls, registered listeners, a reusable function, at least one meaningful validation rule and visible output. Use an array or object where the chosen problem needs records or related state.'),
('Package the work','Include HTML, JavaScript, any CSS and a README with exact opening or running instructions. For TypeScript, include source, configuration, dependencies and emitted browser JavaScript. Confirm file paths after copying the folder.'),
('Rehearse the demonstration','Show normal use, rejected input and repeated interaction. Explain one independent feature and one limitation. The institution\'s summative and final exam remain separate scheduled events.')],
PROJECT,'The starter displays Orders: 0. Total: ₱0. Add a valid order to demonstrate your chosen modification.',
'Submit a solo project with source, README and evidence. Explain a personal change, identify the event path, show invalid input cannot corrupt state, and state a limitation. Use your instructor\'s announced due date and submission channel.',
'A screenshot without runnable files cannot demonstrate the implementation. Reopen the submitted folder and repeat the documented steps before submitting.',fixture=PROJECT_HTML)

def period(n): return 'Prelim' if n<=5 else 'Midterm' if n<=11 else 'Pre-final' if n<=18 else 'Finals'
def assessment(n): return 'Solo mini-capstone' if n==21 else '20 applied questions and two essays' if n==20 else '10-item quiz' if n%2 else 'Coding activity'

# Preserve the revised Prelim lessons, and extract their assessment into the same data source.
old_key=(ROOT/'instructor/ANSWER_KEY.md').read_text(encoding='utf-8')
for n in range(1,6):
    md=(ROOT/f'modules/EDP_M{n:02}.md').read_text(encoding='utf-8')
    title=md.splitlines()[0].split(': ',1)[1]
    desc=['Run JavaScript with Node and the browser console. Compare var, let and const, data types and conversions.',
          'Calculate with arithmetic and assignment operators, compare values and combine conditions.',
          'Use conditions, switch and loops; trace boundaries and prevent infinite repetition.',
          'Define functions, parameters, returns and callbacks; understand block and function scope.',
          'Create and update arrays and objects, process collections, and preview a small DOM listener.'][n-1]
    body=md.split('## B. Main lesson')[1].split('## C. Guided program')[0]
    topics=[]
    for block in re.split(r'^### ',body,flags=re.M)[1:]:
        heading,_,text=block.partition('\n')
        topics.append((heading,text.strip()))
    qa=[]
    if n%2:
        qs=md.split('### 10-item quiz')[1].split('Guided practice is ungraded.')[0]
        questions=re.findall(r'^\d+\. (.+)$',qs,re.M)
        key=re.split(rf'^## Module {n:02}(?::[^\n]*)?\n',old_key,flags=re.M)[1].split('## Module ')[0]
        answers=re.findall(r'^\d+\. (.+)$',key,re.M)
        qa=list(zip(questions,answers))
    practice=md.split('### Guided practice')[1].split('### Connection')[0].strip()
    if n%2==0:
        practice=md.split('### Coding activity')[1].split('Guided practice is ungraded.')[0].strip()
    output=md.split('Expected console output:')[1].split('```text')[1].split('```')[0].strip()
    records.append(dict(n=n,title=title,description=desc,topics=topics,
        code=(ROOT/f'examples/prelims/m{n:02}.js').read_text(encoding='utf-8').strip(),
        output=output,practice=practice,mistake=md.split('### Common mistake and repair')[1].split('### Guided practice')[0].strip(),
        qa=qa,fixture=None,ext='js'))
records.sort(key=lambda d:d['n'])

for d in records:
    n=d['n']; sid=f'{n:02}'; d['period']=period(n);d['assessment']=assessment(n)
    d['example']=f'examples/prelims/m{sid}.js' if n<=5 else f'examples/basics/m{sid}.{d["ext"]}'
    if n>=6:
        write(d['example'],d['code'])
        if d['fixture']:
            doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>EDP M{sid}: {html.escape(d['title'])}</title><script src="m{sid}.js" defer></script><style>body{{font:20px/1.5 'Segoe UI',sans-serif;max-width:850px;margin:40px auto;padding:0 20px}}button,input{{font:inherit;margin:6px;padding:6px}}.ready{{color:#17633d}}li{{margin:12px 0}}</style></head><body><h1>{html.escape(d['title'])}</h1>{d['fixture']}</body></html>'''
            doc=doc.replace('><','>\n<').replace('<style>','<style>\n').replace('</style>','\n</style>')
            write(f'examples/basics/m{sid}.html',doc)
            d['html']=f'examples/basics/m{sid}.html'
        topics='\n\n'.join(f'### {title}\n\n{text}' for title,text in d['topics'])
        if d['ext']=='ts':
            command=f'From examples/basics, run `npm run check`, then `npm run build`, then `node dist/m{sid}.js`. After installing tsx, `npx tsx m{sid}.ts` is the quick execution route; it does not replace the check.'
        elif d['fixture']:
            command=f'Open [m{sid}.html](../examples/basics/m{sid}.html) in a browser. Keep its m{sid}.js companion beside it. The script uses defer and the provided HTML ids. It is browser code, so running it with Node alone does not provide document.'
        else: command=f'From examples/basics, run `node m{sid}.js`.'
        fixture=f'\n### Complete HTML companion\n\n```html\n'+(ROOT/d['html']).read_text(encoding='utf-8')+'```\n' if d['fixture'] else ''
        qs='\n'.join(f'{i}. {q}' for i,(q,a) in enumerate(d['qa'],1))
        assess=qs if n%2 and n<20 else d['practice']
        if n==20: assess=qs+'\n\n'+d['practice']
        targets=[f'Explain {d["topics"][0][0].lower()} using a small example.', 'Run the supplied program and predict its observed behavior.', 'Make and explain one independent change.']
        write(f'modules/EDP_M{sid}.md',f'''# EDP Module {sid}: {d['title']}

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M{sid}.html)

**Period:** {period(n)} · **Meeting:** 60–90 minutes · **Assessment:** {assessment(n)}

## A. Lesson preview

{d['description']}

### Learning targets

1. {targets[0]}
2. {targets[1]}
3. {targets[2]}

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

{topics}

## C. Guided program

{command}

[Complete source](../{d['example']})

```{'typescript' if d['ext']=='ts' else 'javascript'}
{d['code']}
```
{fixture}
### Expected behavior

```text
{d['output']}
```

### Common mistake and repair

{d['mistake']}

### Guided practice

{d['practice']}

## D. Assessment and wrap-up

### {assessment(n)}

{assess}

{'Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.' if n%2==0 and n<20 else ''}

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
''')

write('examples/basics/package.json',json.dumps({'name':'edp-basics-practice','private':True,'type':'commonjs','scripts':{'check':'tsc --noEmit','build':'tsc'},'devDependencies':{'typescript':'5.9.3','@types/node':'24.10.0'}},indent=2))
write('examples/basics/tsconfig.json',json.dumps({'compilerOptions':{'target':'ES2022','module':'NodeNext','moduleResolution':'NodeNext','strict':True,'types':['node'],'outDir':'dist','noEmitOnError':True,'skipLibCheck':True},'include':['m06.ts','m07.ts','m08.ts']},indent=2))
write('examples/basics/README.md','''# Current EDP basics example pack

All lab PCs already have Node.js. M01–M05 use the plain JavaScript files in ../prelims. Run those files using node. M06–M08 use TypeScript; prepare its packages separately. M09 onward uses browser HTML except the M17 timer and M19 console examples.

## TypeScript setup for M06–M08

Open a terminal in this folder. Run `npm install` once, keep the resulting package-lock.json and use `npm ci` for later reproducible installation. These project dependencies pin the compiler to 5.9.3 and Node typings to 24.10.0; they are a course baseline, not a newest-version claim. Initial installation needs internet or a prepared cache.

Run `npm run check`, then `npm run build`. After a successful build, run `node dist/m06.js`, `node dist/m07.js` or `node dist/m08.js`. If PowerShell blocks npm.ps1 use npm.cmd. The compiled files supplied in dist are convenient runnable copies; still check changed TypeScript sources before running rebuilt output.

For a quick runner, optionally install tsx with `npm install -D tsx`, then use `npx tsx m06.ts`. tsx execution does not perform a full type check. See ../../modules/TYPESCRIPT_STARTER_GUIDE.md for the detailed practice guide and toggleTask challenge.

## Browser examples

Open m09.html through m16.html, m18.html, m20.html or m21.html directly in a browser. Keep each JavaScript companion beside its HTML. These pages need no server, database, broker or network API. M20 and M21 reuse the small M18 starter for explanation and project preparation.

Run `node m17.js` for the timer trace and `node m19.js` for review. Browser files use document and must be opened through their HTML rather than executed as console programs.

## Expected limits

All application state is in memory and resets on reload. These are small teaching examples, not persistent or multi-user services. Advanced examples elsewhere in the old pack are historical references and are not required by the current module sequence.
''')

write('instructor/authoring/current-course.json',json.dumps(records,ensure_ascii=False,indent=2))
rows='\n'.join(f'| {d["n"]:02} | {period(d["n"])} | [{d["title"]}](modules/EDP_M{d["n"]:02}.md) | {d["description"]} |' for d in records)
write('EDP_compiled contents.md',f'''# Event-driven Programming revised table of contents

**Approved sequence, applied 24 November 2026.** JavaScript fundamentals first, TypeScript basics next, then DOM events and small interactive applications. This is the current topic sequence for all 21 module notes and HTML decks.

## Complete module contents

| Module | Period | Lesson | Lesson description |
| --- | --- | --- | --- |
{rows}

## Pacing and assessments

Prelim M01–M05, Midterm M06–M11, Pre-final M12–M18 and Finals M19–M21. These are prepared lessons, not guaranteed calendar dates. Use 60–90 minutes per lesson and adjust practice to readiness. Keep summative-before-periodical and final exam slots separate.

Odd modules through M19 use one 10-item quiz. Even modules through M18 use one coding activity. M20 uses 20 applied questions and two short essays; M21 is the solo mini-capstone and readiness demonstration. Guided practice is ungraded. M05's DOM/listener preview is orientation, excluded from its quiz.

## Event vocabulary

- **Event:** a signal dispatched when something happens, such as click, load or keydown.
- **Event listener:** a function registered to react to a specific event.
- **Event object:** details about the occurrence. Available properties depend on event type.
- **Event loop:** the host coordinates queued work so eligible callbacks can execute after current synchronous work finishes. Later microtasks and rendering also affect scheduling; not every event is asynchronous.

JavaScript supports event-driven programming, while ordinary statements execute in sequence. Browser APIs supply DOM events and scheduling. Node provides a different host environment and does not supply a browser document by default.

## Setup and course materials

All lab PCs already have Node.js. Use [Prelim examples](examples/prelims/README.md), [later basics examples](examples/basics/README.md), the [TypeScript starter guide](modules/TYPESCRIPT_STARTER_GUIDE.md) and the [HTML presentation index](presentations/index.html). TypeScript packages need separate preparation.

The previous advanced course is preserved under research/archive/course-before-basics-2026-11-24. Brokers, RxJS, distributed messaging, event sourcing, CQRS, sagas and production infrastructure are outside this revised basics course. They are historical reference material, not current assessed requirements.

Definitions and further reading: [MDN events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events), [execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model), [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html). The previously supplied [architecture article](https://medium.com/@satnammca/event-based-architectures-in-javascript-what-they-are-why-they-matter-and-how-to-build-them-285a4c400005) is optional later reference, not a Prelim topic.
''')

write('modules/README.md',f'''# Current EDP module index

All 21 lessons now follow the approved basics sequence, revised 24 November 2026. Start with JavaScript, continue with TypeScript, then learn DOM events and build a small interactive project.

| Module | Period | Lesson | Description |
| --- | --- | --- | --- |
{rows.replace('(modules/','(')}

[Full contents](../EDP_compiled%20contents.md) · [HTML decks](../presentations/index.html) · [TypeScript starter guide](TYPESCRIPT_STARTER_GUIDE.md) · [Instructor answers](../instructor/ANSWER_KEY.md)
''')

keys=[]
for d in records:
    n=d['n']
    content='\n'.join(f'{i}. {a}' for i,(q,a) in enumerate(d['qa'],1)) if d['qa'] else d['practice']+'\n\nExpected reference behavior: '+d['output']
    if n==20: content+='\n\nEach essay: accurate explanation 2, concrete code example 1, justified reasoning 1, observable evidence 1.'
    if n==21: content+='\n\nSuggested 20-point project rubric: working core 6, validation 4, independent change 4, explanation 4, reproducible setup 2. Apply institutional weighting.'
    keys.append(f'## Module {n:02}: {d["title"]}\n\n{content}')
write('instructor/ANSWER_KEY.md','# Current EDP answers and scoring\n\nRevised for all 21 basic modules on 24 November 2026. Odd quizzes through M19 have 10 items at one point each. M20 has 20 applied items plus two essays. Accept equivalent accurate wording and behavior.\n\n'+'\n\n'.join(keys))
write('instructor/COVERAGE_MAP.md','# Current EDP coverage map\n\nEvery current module has a matching HTML deck and runnable reference.\n\n'+'\n\n'.join(f'## M{d["n"]:02}: {d["title"]}\n\n'+ '\n'.join('- '+t[0] for t in d['topics'])+f'\n\nExample: {d["example"]}. Assessment: {assessment(d["n"])}.' for d in records))
write('instructor/TEACHING_GUIDE.md','''# EDP basics teaching guide

## Current sequence

Teach the approved 21-module sequence in the compiled contents and module index. Prelims are JavaScript fundamentals. M06–M08 introduce TypeScript gradually. M09–M17 develop DOM and event handling. M18 integrates a small application; M19–M21 prepare and explain the solo project.

All lab PCs already have Node.js. Prepare TypeScript packages separately. Plain JavaScript console examples need no npm packages. Browser examples open directly from their HTML files and require no server. Use the TypeScript starter guide for installation and the distinction between checking and running.

## Pacing

Use 60–90 minutes per lesson. Ask students to predict, run, explain and independently modify. If a checkpoint fails, use a smaller input rather than introducing another abstraction. Prelims do not require TypeScript, async syntax or advanced event infrastructure. M05's listener preview is orientation only.

Odd modules through M19 have one 10-item quiz; even modules through M18 have one coding task. Guided practice is ungraded. M20 has applied questions and two short essays; M21 is the project. Keep summative and periodical exams separate. Use the current answer key instead of archived presentation question banks.

## Projects

Require a small working interaction, reusable function, validation and visible output. Use arrays/objects where appropriate. Students demonstrate success, rejected input, repeated interaction, an independent feature and an honest limitation. In-memory data is acceptable; persistence and multi-user services are not required. TypeScript source should include reproducible build instructions and emitted browser JavaScript if used.

## Material status

The current source is modules/EDP_M01.md through EDP_M21.md, examples/prelims and examples/basics. HTML decks are generated by presentations/build-decks.mjs. EDP_updated and EDP_updated.zip are refreshed distribution copies after validation. offline-lab/START-LAB.cmd uses the current examples. Older advanced scripts and research are historical references only.

The previous course is archived under research/archive/course-before-basics-2026-11-24. Do not rerun update-prelims-2026-11-24.py: it belongs to the earlier five-module revision. Author the current course using revise-course-basics.py and regenerate decks after module changes. Validation scope is recorded in VALIDATION.md.
''')
write('README.md','''# Event-driven Programming basics course

**All 21 topics now follow the approved basics sequence, updated 24 November 2026.** Prelims focus on JavaScript. TypeScript basics follow, then HTML/DOM events and a small event-driven project.

- [Complete table of contents and lesson descriptions](EDP_compiled%20contents.md)
- [Current 21 module notes](modules/README.md)
- [Open the HTML presentation index](presentations/index.html)
- [JavaScript Prelim setup](examples/prelims/README.md)
- [TypeScript and later basics examples](examples/basics/README.md)
- [TypeScript starter guide](modules/TYPESCRIPT_STARTER_GUIDE.md)
- [Instructor guide](instructor/TEACHING_GUIDE.md)
- [Current validation](instructor/VALIDATION.md)

All lab PCs already have Node.js. The Prelim JavaScript examples run immediately with node. Prepare TypeScript packages separately. Browser examples use their companion HTML pages.

Use this course tree or the refreshed EDP_updated distribution and ZIP. The previous advanced course is preserved under research/archive/course-before-basics-2026-11-24. Old architecture reports, visual plans and advanced example filenames are references only, outside the current assessed topics.
''')
write('RESEARCH_PLAN.md','''# EDP current topic plan

The approved 21-module basics sequence replaces the earlier architecture-heavy research plan. See [the current contents](EDP_compiled%20contents.md) for the complete lesson descriptions and [the module index](modules/README.md) for authored lessons. Older research plans are historical reference material in research/archive/course-before-basics-2026-11-24.
''')
print('Authored 21-module source, 16 replacement lessons, examples, contents and instructor guides.')
