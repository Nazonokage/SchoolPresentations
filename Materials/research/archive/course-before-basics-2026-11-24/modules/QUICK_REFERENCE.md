# EDP quick reference and glossary

[Module index](README.md)

## Beginner event vocabulary


| Term | Beginner explanation | Example or detail |
| --- | --- | --- |
| Event | A signal dispatched when something happens | `click`, `load`, `keydown` |
| Event listener | A function registered to run when a specific event occurs | `button.addEventListener("click", showMessage)` |
| Event object | An object carrying details about the occurrence | `event.target`, `event.currentTarget`, `event.key` on keyboard events, `event.clientX` on mouse events |
| Event loop | The host coordinates queued work so an eligible callback can run after current synchronous work finishes | A click handler waits while the current code is running. Microtasks also affect scheduling. |

`target` identifies the element where an event originated, while `currentTarget` identifies the element whose listener is currently executing. Available properties depend on the event type. A keyboard event has `key`; a basic `Event` does not promise mouse coordinates.

JavaScript supports event-driven programs. Ordinary JavaScript statements still execute in sequence, and browser APIs supply DOM events and scheduling. Registering a listener does not immediately call it. A handler runs its synchronous code to completion before another queued task runs.

The event-loop description is a beginner model. Detailed tasks, microtasks and timer ordering belong to the later event-driven unit. Events can also be dispatched synchronously by code, so every event does not necessarily wait in a task queue.

Sources for the beginner definitions: [MDN Event](https://developer.mozilla.org/en-US/docs/Web/API/Event), [addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener), and [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model).

## Later-course reference glossary



| Term | Plain meaning | Remember |
| --- | --- | --- |
| Callback | Function passed for another operation to invoke | Pass the function; do not accidentally call it during registration |
| Event | Reported occurrence | UI names and domain-event names follow their own contracts |
| Command | Request to do something | It can be rejected |
| Query | Request for information | It should not secretly change domain state |
| Payload | Data carried with an event | Validate external data at runtime |
| Listener | Function reacting to an occurrence | Its owner must define cleanup |
| Observer | Subject notifies registered observers | It need not be asynchronous |
| Pub/Sub | Publications routed through topics/channels | A bus does not remove contract coupling |
| Promise | One eventual fulfillment or rejection | Await or return it; handle failure |
| Concurrency | Overlapping progress | It does not guarantee CPU parallel execution |
| Backpressure | Capacity feedback toward a producer | Define bounded buffers and overflow policies |
| Subscription | Active observation of a stream | Unsubscribe when its owner ends |
| State machine | States and allowed transitions | Reject invalid actions even if the UI hides them |
| Idempotency | Repetition without an extra unintended effect | Stable IDs and atomic durable handling may be needed |
| Outbox | Pending publication recorded with a business change | Relay delivery may still duplicate |
| Inbox | Consumer record of received/processed IDs | Record it atomically with the intended effect |
| Projection | Readable view derived from events | It can lag; rebuilding should avoid side effects |
| Snapshot | Derived state at a known sequence | It shortens replay; it is not a replacement for schema rules |
| CQRS | Separate write and read responsibilities | Does not inherently require separate services/databases |
| Saga | Multi-step workflow with local commits and recovery | Compensation can fail or be imperfect |
| Correlation ID | Context connecting related work | It is not proof of identity |

## Small syntax reminders

```javascript
const food = 'Bread';
let count = 0;
function add(a, b) { return a + b; }
if (count === 0) console.log('No orders');
for (const price of [25, 35]) console.log(price);
const handle = setTimeout(() => console.log('Later'), 1000);
clearTimeout(handle);
```

Browser listener pattern: select a real element, register `addEventListener(type, handler)`, update with `textContent`, and remove with the same handler reference or an AbortSignal. Node emitter pattern: `on`, `emit`, `once`, `off`; remember the special unhandled `error` event behavior. These are different APIs.

`preventDefault` cancels a cancelable default action; `stopPropagation` affects propagation. `event.target` identifies the origin; `event.currentTarget` identifies the current listener target. `await` yields that async function; it does not move a CPU loop into a worker.

## Debugging order

1. Confirm runtime, current folder and command.
2. Read the first useful error and identify its file/line.
3. Check whether the listener was registered before the occurrence.
4. Trace the payload and validate its shape.
5. Check the current state and whether the action is allowed.
6. Inspect promise rejection, stale response or duplicate delivery.
7. Dispose resources and repeat the test with a fresh instance.

Use the full lesson and its linked documentation for environment-specific details; this sheet is a reminder, not a replacement for them.
