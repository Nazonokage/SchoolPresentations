# EDP Module 17: The Event Loop and Basic Timers

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M17.html)

**Period:** Pre-final · **Meeting:** 60–90 minutes · **Assessment:** 10-item quiz

## A. Lesson preview

Understand synchronous work and queued callbacks. Use timers and cancellation, and trace simple output without advanced async architecture.

### Learning targets

1. Explain synchronous execution using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Synchronous execution

Ordinary statements execute in order. The call stack tracks active function calls. The host coordinates later work; an eligible queued task does not interrupt the current synchronous code.

### The event loop model

After current work finishes, queued work can be selected. Browsers also process microtasks and have rendering opportunities. This beginner model is not a claim that all callbacks use one universal FIFO queue.

### Timeout and interval

setTimeout schedules one callback after at least the requested delay, subject to host scheduling. setInterval requests recurring callbacks. A delay is not an exact deadline or a pause of the whole program.

### Cancellation and responsiveness

Save the timer handle and pass it to clearTimeout or clearInterval. Cancellation cannot undo completed work. A long synchronous loop blocks responsiveness; a timer does not turn CPU work into parallel execution.

## C. Guided program

From examples/basics, run `node m17.js`.

[Complete source](../examples/basics/m17.js)

```javascript
console.log("A: start");
const cancelled = setTimeout(() => {
  console.log("This should not appear");
}, 50);
clearTimeout(cancelled);
setTimeout(() => {
  console.log("B: timer callback");
}, 20);
console.log("C: end");
```

### Expected behavior

```text
A: start
C: end
B: timer callback
```

### Common mistake and repair

A zero-delay timer does not interrupt currently executing code. A busy loop used as a delay can freeze the interface.

### Guided practice

Predict the output before running. Change the delay to zero and explain why the timer still follows the synchronous messages. Then demonstrate cancellation. Optionally build a small interval counter and stop it after three updates.

## D. Assessment and wrap-up

### 10-item quiz

1. What does the call stack track?
2. Does setTimeout pause the whole program?
3. What unit is the timeout delay in?
4. What is the shown output order?
5. Does changing the shown delay to zero put B before C?
6. What happens to the cancelled timer's message?
7. Which function cancels a pending timeout?
8. Which function cancels an interval?
9. Is the timer delay an exact execution guarantee?
10. Why does a long synchronous loop harm responsiveness?



Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
