# Event-driven Programming revised table of contents

**Approved sequence, applied 24 November 2026.** JavaScript fundamentals first, TypeScript basics next, then DOM events and small interactive applications. This is the current topic sequence for all 21 module notes and HTML decks.

## Complete module contents

| Module | Period | Lesson | Lesson description |
| --- | --- | --- | --- |
| 01 | Prelim | [Running JavaScript, Variables and Data Types](modules/EDP_M01.md) | Run JavaScript with Node and the browser console. Compare var, let and const, data types and conversions. |
| 02 | Prelim | [Arithmetic and Other Operators](modules/EDP_M02.md) | Calculate with arithmetic and assignment operators, compare values and combine conditions. |
| 03 | Prelim | [Control Structures and Loops](modules/EDP_M03.md) | Use conditions, switch and loops; trace boundaries and prevent infinite repetition. |
| 04 | Prelim | [Functions, Parameters, Return Values and Scope](modules/EDP_M04.md) | Define functions, parameters, returns and callbacks; understand block and function scope. |
| 05 | Prelim | [Arrays and Objects with a DOM and Events Preview](modules/EDP_M05.md) | Create and update arrays and objects, process collections, and preview a small DOM listener. |
| 06 | Midterm | [Getting Started with TypeScript](modules/EDP_M06.md) | Set up TypeScript using the installed Node.js runtime. Understand the compiler, tsx, tsconfig.json, and the difference between checking, running and compiling. |
| 07 | Midterm | [TypeScript Types and Functions](modules/EDP_M07.md) | Use inference and annotations for primitive values. Add parameter and return types to familiar functions and repair compiler errors. |
| 08 | Midterm | [TypeScript Arrays, Objects and Narrowing](modules/EDP_M08.md) | Describe arrays, tuples and object shapes. Introduce optional properties, union types and narrowing, then return an updated copy of a task. |
| 09 | Midterm | [HTML and DOM Basics](modules/EDP_M09.md) | Link JavaScript to HTML, select elements, check missing selections, and change page text, values and classes. |
| 10 | Midterm | [Events and Event Listeners](modules/EDP_M10.md) | Recognize events, handlers, listeners and event objects. Register a named function and trace a counter from click to state change to display. |
| 11 | Midterm | [Inputs, Forms and Submission Events](modules/EDP_M11.md) | Read input values, distinguish input/change/submit, prevent a form reload, and convert numeric text before displaying a result. |
| 12 | Pre-final | [Event Objects, Keyboard and Mouse Events](modules/EDP_M12.md) | Inspect event type, target, currentTarget, key and mouse coordinates using small keyboard and pointer interactions. |
| 13 | Pre-final | [Conditions and Validation Inside Handlers](modules/EDP_M13.md) | Use conditions and early returns to reject blank, invalid or out-of-range input before changing state. |
| 14 | Pre-final | [Arrays, Objects and Dynamic Page Content](modules/EDP_M14.md) | Store records in an array and render them using createElement, textContent and DOM insertion. Add and remove list items. |
| 15 | Pre-final | [Scope, Shared State and Listener Cleanup](modules/EDP_M15.md) | Explain state retained through outer scope. Recognize duplicate registrations, remove named listeners and use once for one-time reactions. |
| 16 | Pre-final | [Event Flow, Bubbling and Delegation](modules/EDP_M16.md) | Trace events through nested elements, distinguish default actions from propagation, and delegate dynamic button handling to a parent. |
| 17 | Pre-final | [The Event Loop and Basic Timers](modules/EDP_M17.md) | Understand synchronous work and queued callbacks. Use timers and cancellation, and trace simple output without advanced async architecture. |
| 18 | Pre-final | [Building a Small Event-Driven Application](modules/EDP_M18.md) | Combine functions, validation, arrays, DOM updates and listeners. Separate calculation, state changes and rendering in one manageable application. |
| 19 | Finals | [Fundamentals Review and Debugging Practice](modules/EDP_M19.md) | Review JavaScript, TypeScript basics, DOM operations and handlers. Repair common mistakes using small reproducible cases. |
| 20 | Finals | [Applied Knowledge and Project Explanation](modules/EDP_M20.md) | Apply basic concepts to project scenarios. Trace a handler and use questions and short essays to prepare an explanation of personal code. |
| 21 | Finals | [Solo Mini-Capstone and Final Readiness](modules/EDP_M21.md) | Complete a small project and prepare runnable files, setup instructions, success/failure demonstrations and an explanation of an independent modification. |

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
