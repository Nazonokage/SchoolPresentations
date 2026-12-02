# Event-Driven Programming in JavaScript and TypeScript

**Current revision:** 24 November 2026. **Prelims:** JavaScript basics taught across five lessons. **Later:** TypeScript followed by deeper event-driven programming. This replaces the compressed Day 1 refresher approach.

## Course sequence

| Period | Modules | Teaching focus |
| --- | --- | --- |
| Prelim | M01–M05 | Running JavaScript, data types, operators, control structures, functions and scope, arrays and objects. Small optional DOM/listener preview at the end. |
| Midterm | M06–M11 | Begin with a JavaScript-to-TypeScript bridge, then event vocabulary, DOM listeners and event objects, event-loop basics and subsequent event-driven topics as readiness allows. |
| Pre-final | M12–M18 | Existing event-driven applications and architecture material retained for later use. Select depth to match student readiness. |
| Finals | M19–M21 | Review, defense preparation and solo mini-capstone readiness. |

Only the Prelim lessons and their assessments are rewritten in this revision. Later numbered chapters below remain the existing authored reference sequence. Before using M06, teach the bridge below and revisit the earlier event-loop, DOM and Node-event lessons from the archive as needed. Existing later chapters assume that earlier event material, so they are not automatically ready to follow the new Prelim prerequisites unchanged.

## Prelim lesson plan

| Module | Main topic | Assessment |
| --- | --- | --- |
| 01 | [Running JavaScript, Variables and Data Types](modules/EDP_M01.md) | 10-item quiz |
| 02 | [Arithmetic and Other Operators](modules/EDP_M02.md) | Coding activity |
| 03 | [Control Structures and Loops](modules/EDP_M03.md) | 10-item quiz |
| 04 | [Functions, Parameters, Return Values and Scope](modules/EDP_M04.md) | Coding activity |
| 05 | [Arrays and Objects with a DOM and Events Preview](modules/EDP_M05.md) | 10-item quiz |

Give the fundamentals time to settle. Students first predict output, run code, explain the responsible line and make an independent change. Keep summative-before-periodical exams separate from these five teaching modules. Preserve one quiz on odd modules and one coding activity on even modules; classroom practice remains ungraded.

**Prelim assessment boundary:** No TypeScript syntax, promises, async/await, timer ordering, Node EventEmitter, RxJS, cancellation or architecture. The M05 DOM/listener demonstration and event definitions are orientation only. The later event-driven unit will teach and assess these concepts properly.

## Module 1: Running JavaScript, Variables and Data Types

- Run a small program in the browser console and from a saved file.
- Compare var, let and const, choose an appropriate declaration, and identify the type of a value.
- Distinguish numeric values from text before performing a calculation.

**Guided work:** m01.js. **EDP connection:** A later input event will supply a string from an HTML input. These type and conversion skills will make its handler produce the correct result.

## Module 2: Arithmetic and Other Operators

- Calculate results using arithmetic and assignment operators.
- Compare values with strict equality and relational operators.
- Combine Boolean conditions and explain simple type conversion.

**Guided work:** m02.js. **EDP connection:** A future Calculate button will call a function containing these same operators. First make the calculation correct without a button.

## Module 3: Control Structures and Loops

- Choose a branch with if/else or switch.
- Trace for, while and for...of loops.
- Repair an incorrect condition or a loop that fails to stop.

**Guided work:** m03.js. **EDP connection:** A handler later uses if/else to validate input. Loops process existing data; listeners let the browser notify us about future interactions.

## Module 4: Functions, Parameters, Return Values and Scope

- Define and call a function with arguments.
- Distinguish returning a value from printing one.
- Explain block scope, outer state and a callback reference.

**Guided work:** m04.js. **EDP connection:** An event handler is a function. Its parameters can receive event details, and its scope can retain page state between clicks.

## Module 5: Arrays and Objects with a DOM and Events Preview

- Read and update array items and object properties.
- Combine a loop and a function to process an array of objects.
- Recognize an HTML element, a DOM selection and a registered listener.

**Guided work:** m05.js. **EDP connection:** The later order-form handler will read input, create an object, add it to an array and update the DOM. Every step reuses these Prelim skills.

## Event vocabulary for the later unit


| Term | Beginner explanation | Example or detail |
| --- | --- | --- |
| Event | A signal dispatched when something happens | `click`, `load`, `keydown` |
| Event listener | A function registered to run when a specific event occurs | `button.addEventListener("click", showMessage)` |
| Event object | An object carrying details about the occurrence | `event.target`, `event.currentTarget`, `event.key` on keyboard events, `event.clientX` on mouse events |
| Event loop | The host coordinates queued work so an eligible callback can run after current synchronous work finishes | A click handler waits while the current code is running. Microtasks also affect scheduling. |

`target` identifies the element where an event originated, while `currentTarget` identifies the element whose listener is currently executing. Available properties depend on the event type. A keyboard event has `key`; a basic `Event` does not promise mouse coordinates.

JavaScript supports event-driven programs. Ordinary JavaScript statements still execute in sequence, and browser APIs supply DOM events and scheduling. Registering a listener does not immediately call it. A handler runs its synchronous code to completion before another queued task runs.

The event-loop description is a beginner model. Detailed tasks, microtasks and timer ordering belong to the later event-driven unit. Events can also be dispatched synchronously by code, so every event does not necessarily wait in a task queue.


Additional later-course reading supplied by the instructor: [Event-based architectures in JavaScript](https://medium.com/@satnammca/event-based-architectures-in-javascript-what-they-are-why-they-matter-and-how-to-build-them-285a4c400005). Use the MDN definitions in the lesson for the beginner execution model. Architecture details are later reference material.

## JavaScript to TypeScript bridge after Prelims

Use the [TypeScript starter guide](modules/TYPESCRIPT_STARTER_GUIDE.md) and its complete practice file. All lab PCs already have Node.js; the guide prepares the additional compiler and runner packages.

1. Reuse a familiar JavaScript function before adding syntax. Identify which inputs and return values are numbers, strings or Booleans.
2. Explain inference, explicit annotations and typed parameters/returns. Begin with `function total(price: number, quantity: number): number { return price * quantity; }`.
3. Describe arrays and object shapes, then a simple interface. Introduce union types and null checks before typed DOM selection.
4. Show how the compiler checks a .ts source and emits .js for an HTML page. Load the emitted JavaScript in the browser. Ordinary HTML script tags do not run TypeScript annotations. Running code and type-checking are separate operations.
5. Compare a compile-time type mistake with invalid runtime input. A type annotation does not validate a user's typed text. Introduce safe conversion and runtime checks.
6. Teach DOM selection, addEventListener, callback reference, the event object, input/change/submit/keydown, preventDefault, target/currentTarget and simple bubbling. Then introduce event-loop scheduling with small output traces. Move to typed events only after these checkpoints.

The original M02–M05 lessons are preserved in [the previous Prelim archive](research/archive/prelims-before-2026-11-24/INDEX.md) for later event-driven teaching. Their old Prelim labels describe the earlier plan. Node emitters and other extensions follow the browser event fundamentals.

## Later event-driven chapters retained for subsequent teaching

The M06–M21 material below is retained reference content. Its prerequisite statements referring to the old M01–M05 require the bridge just described. The TypeScript starter guide now supplies the setup and basic-type bridge. The later meeting-by-meeting event-driven sequence still needs to be aligned when that unit is prepared. Keep the existing advanced chapters available without requiring their tools during Prelims.

## Module 6: Type-Safe Event Systems in TypeScript

**Assessment plan:** One coding activity. Submit a typed event map with a valid payload, a compile-time invalid example and a rejected runtime payload. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Midterm. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 6.1 Strengthening the starter types

Payload interfaces/type aliases, optional properties, unions, strict null checking; compile-time versus runtime contracts.


### 6.2 DOM typings and narrowing

Element queries, EventTarget/null checks, target/currentTarget limitations, safe delegation, avoiding unverified assertions.


### 6.3 Event maps and generic APIs

Event-name → payload map; keyof, indexed access, mapped/conditional types; introduce one typed on/emit signature at a time.


### 6.4 Typed custom events and domain unions

CustomEvent<T>, declaration merging as an extension; discriminated unions and exhaustive handlers.


### 6.5 Typed emitter behavior

on/off/once, unsubscribe function, snapshot versus live iteration, reentrancy, listener error and async policies.


### 6.6 Node typing and runtime schemas

Compatible @types/node/EventEmitter support; handwritten guards first, Zod/Valibot as schema-library options; version payloads deliberately.


**Guided program / exercise:** Small typed order bus; intentionally send a wrong payload, then reject malformed external data at runtime.

**Expected evidence:** Type checks catch mismatches; runtime checks reject untrusted data; unsubscribe semantics are specified.

**Depth and pacing:** Core: typed records and one event map. A publishable generic library is a stretch, not a prerequisite for later architecture.


## Module 7: Core Patterns, State Machines, and Framework Connections

**Assessment plan:** 10-item quiz. Classify event/command/query; reject an invalid state transition and explain Observer versus Pub/Sub. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Midterm. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 7.1 Observer versus Pub/Sub in depth

References, intermediaries, subscription ownership, coupling and testing boundaries.


### 7.2 Mediator and event bus

Route messages deliberately; avoid a global bus that hides every dependency.


### 7.3 Commands, facts, and queries

Responsibility, acknowledgment, event notification versus event-carried state transfer, thin/fat payload trade-offs.


### 7.4 State machines

States, transitions, guards and invalid actions; pure reducers; correlation between incoming event and state change.


### 7.5 Framework and reactive connections

React event/effect cleanup, Vue/Angular handling as comparison; signals versus event streams, state versus occurrence.


### 7.6 Domain modeling

Event storming walkthrough and past-tense domain events; do not turn every direct function call into a message.


**Guided program / exercise:** Model waiting → preparing → ready → collected with explicit invalid-transition feedback.

**Expected evidence:** Draw the event flow and test valid/invalid transitions without a framework dependency.

**Depth and pacing:** Core: patterns and small machine. Framework APIs/signals are comparisons; do not switch the required stack to React or Python.


## Module 8: Reactive Programming and RxJS Streams

**Assessment plan:** One coding activity. Submit the prepared reactive search example with one operator change and subscription cleanup; compare its behavior with plain JS. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Midterm. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 8.1 Reactive vocabulary

Observable, observer, subscription, next/error/complete; cold/hot and unicast/multicast concepts.


### 8.2 Stream creation and transformation

fromEvent, map, filter, tap; connect existing DOM events to a stream.


### 8.3 Time and higher-order operators

debounceTime, distinctUntilChanged, switchMap versus concatMap/mergeMap/exhaustMap; cancellation depends on the underlying operation.


### 8.4 Error, lifetime, and sharing

catchError/finalize, takeUntil, subscription disposal, Subject/BehaviorSubject, share/shareReplay trade-offs.


### 8.5 Stream testing

Marble-diagram reading and virtual time; compare with the plain-JS implementation.


**Guided program / exercise:** Rebuild the familiar search box as a short RxJS pipeline using a prepared environment.

**Expected evidence:** Explain the selected operator and show disposed subscriptions stop reacting.

**Depth and pacing:** Practical introduction plus operator reference. Exact APIs/version and executable examples need verification; no claim that the earlier client-rendered docs shell verified every operator.


## Module 9: Client–Server Real-Time Events and Messaging Channels

**Assessment plan:** 10-item quiz. Select SSE versus WebSocket for a scenario; explain connection loss, validation and authentication boundaries. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Midterm. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 9.1 Transport selection

Polling/long polling, SSE, WebSocket and Socket.IO; one-way versus two-way needs; Socket.IO is not raw WebSocket.


### 9.2 Connection lifecycle

Open/message/error/close, intentional disposal, reconnect/backoff and connection state in the UI.


### 9.3 Message identity and safety

Validate messages, identify sender/session, sequence/replay considerations, authentication boundaries, origin checks.


### 9.4 Browser channels

BroadcastChannel, storage notifications and postMessage; targetOrigin and incoming origin/source/data checks.


### 9.5 Real-time deployment concerns

Heartbeats, disconnect recovery, slow consumers and scaling questions; distinguish simulation from actual transport.


**Guided program / exercise:** Campus live-announcement board using a local event fixture, then an instructor-provided SSE or WebSocket service.

**Expected evidence:** Messages update the board; disconnection and cleanup are visible; simulations are labeled.

**Depth and pacing:** Core: transport comparison and one local demonstration. Deployments and public echo endpoints are optional, not assumed stable.


## Module 10: Streams, Backpressure, Workers, and Background Work

**Assessment plan:** One coding activity. Submit a bounded stream/backpressure trace; a worker comparison is optional, not a second graded activity. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Midterm. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 10.1 Stream model

Readable/Writable/Transform; data/end/error/close/drain; choosing one consumption style.


### 10.2 Pipeline lifecycle

stream/promises pipeline, error forwarding, completion and resource cleanup.


### 10.3 Backpressure and bounded buffers

write false/drain; high-water marks; pause/resume; queue capacity and overflow policy.


### 10.4 Async iterables

for await, producer/consumer rates, cancel/return/finally behavior.


### 10.5 CPU work and workers

Web Workers versus worker_threads; message passing, serialization/transfer concepts, termination; chunk-and-yield alternative.


### 10.6 Scheduling and shutdown boundaries

Foreground timers versus OS background services; drain pending work before closing a worker or pipeline.


**Guided program / exercise:** A prepared log-processing pipeline and a short responsive-UI comparison.

**Expected evidence:** Identify the slow consumer, enforce a small buffer policy, and dispose resources.

**Depth and pacing:** Core: one pipeline/backpressure trace. Worker implementation is a prepared demonstration or stretch.


## Module 11: Testing and Debugging Event-Driven Programs

**Assessment plan:** 10-item quiz. Read a failing test, identify the faulty listener or cleanup and select a meaningful assertion. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Midterm. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 11.1 Test design

Normal/boundary/failure/recovery cases; assertions for handlers and pure transition functions.


### 11.2 Listener contract tests

Order, once, unsubscribe during dispatch, duplicate registration, reentrancy, throwing and rejecting listeners.


### 11.3 Async and timing tests

Dependency-injected clock/scheduler, fake timers, deterministic waits and cancellation; avoid fragile sleeps.


### 11.4 Tools and layers

Node test runner; Vitest/Jest as alternatives; unit versus integration; RxJS marble tests.


### 11.5 Debugging tools

Breakpoints, async stack traces, structured event timeline, listener/resource leaks, timer/CPU profiling.


### 11.6 Integration environments

Testcontainers/broker test idea; do not require Docker for the core test exercise.


**Guided program / exercise:** Test and repair the typed bus or state machine built earlier.

**Expected evidence:** Show a failing regression test, its repair, and passing normal/error/cleanup tests.

**Depth and pacing:** Core practical tests; profiling, marbles and container integration are selected demonstrations.


## Module 12: Distributed Messaging, Brokers, and Event Streaming

**Assessment plan:** One coding activity. Submit a local queue versus broadcast simulation and label its difference from a real persistent broker. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Pre-final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 12.1 From local to distributed

Process/network boundaries, direct transports versus broker mediation; broker is an architectural option, not universally required.


### 12.2 Messaging models

Point-to-point/work queues, competing consumers, fan-out/fan-in, Pub/Sub and request/reply.


### 12.3 Broker concepts

Queue, exchange, routing key, topic, partition, consumer group and retention; terminology is product-specific.


### 12.4 RabbitMQ and Kafka comparison

Routing/queues versus retained partitioned logs and replay; JavaScript client walkthrough with a prepared service.


### 12.5 Other platforms

Redis Streams, NATS, Pulsar; SQS/SNS/EventBridge, Google Pub/Sub, Azure Service Bus as a comparative catalog.


**Guided program / exercise:** Route order notifications to several consumers in a local simulation and inspect one broker diagram.

**Expected evidence:** Choose queue versus Pub/Sub versus log for a stated need and explain the delivery path.

**Depth and pacing:** Architecture module with a runnable local model. Broker installation and multiple cloud accounts are optional.


## Module 13: Delivery Guarantees, Ordering, and Reliable Consumers

**Assessment plan:** 10-item quiz. Trace duplicate delivery, retry limits and a dead-letter outcome; distinguish idempotency from global exactly-once claims. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Pre-final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 13.1 Guarantee scope

At-most-once, at-least-once and exactly-once claims; distinguish broker guarantees from end-to-end side effects.


### 13.2 Acknowledgment and failure windows

Crash before/after side effects and acknowledgment; redelivery scenarios.


### 13.3 Idempotency

Event IDs, deduplication, unique constraints, inbox records and bounded retention.


### 13.4 Ordering

Per-key/per-partition constraints; concurrent consumers, sequence numbers and late events.


### 13.5 Retries and poison messages

Bounded exponential backoff/jitter, retry budgets, dead-letter queues, inspection and replay.


### 13.6 Backlog policy

Consumer lag, queue depth, overflow, load shedding and throttling; never silently drop critical work.


**Guided program / exercise:** Deliver an order twice and inject a transient failure in a bounded local queue.

**Expected evidence:** The completed order side effect occurs once by explicit deduplication policy; retry count is bounded.

**Depth and pacing:** Core simulation plus architectural reasoning. Do not call a toy Set-based deduplicator a durable exactly-once system.


## Module 14: Reliable Publication, Outbox/Inbox, and Event Contracts

**Assessment plan:** One coding activity. Submit a small outbox/failure-window model plus version validation; label whether storage is simulated or persistent. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Pre-final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 14.1 Dual-write problem

Business data committed but event not published, or event published before a failed business write.


### 14.2 Transactional outbox

Business update and pending event in one database transaction; relay/polling or CDC; delivery still may duplicate.


### 14.3 Inbox and consumer transaction

Record processed identity alongside local state where possible; coordinate acknowledgments.


### 14.4 Schema evolution

Versioned payloads, compatibility, optional/required fields, deprecation and contract tests.


### 14.5 Event envelopes and CloudEvents

ID, source, type, time, data; common envelope versus application payload; JSON Schema/Avro/Protobuf and registry overview.


### 14.6 Privacy and replay

Data minimization, sensitive fields, retention and replay access; migration and operational ownership.


**Guided program / exercise:** Trace the failure windows in an outbox diagram and validate two event-schema versions.

**Expected evidence:** Explain why a relay can republish and why consumer idempotency still matters.

**Depth and pacing:** Design exercise with a small local model. Database transaction/CDC production setup is an extension.


## Module 15: Event Sourcing, Replay, and Read Projections

**Assessment plan:** 10-item quiz. Rebuild state from a short event history; distinguish a projection from external side effects during replay. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Pre-final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 15.1 Event store versus ordinary log

Append-only domain-event history as the source of state; logging alone is not event sourcing.


### 15.2 Aggregate lifecycle

Command validation, emitting a new event, applying events, version and expected-version checks.


### 15.3 Replay and projections

Pure replay to rebuild state; avoid repeating real external side effects; read projections/materialized views.


### 15.4 Snapshots and evolution

Snapshot purpose, schema changes/upcasting, historical interpretation.


### 15.5 Trade-offs and fit

Auditability/reconstruction versus complexity, querying, concurrency and data-lifecycle obligations.


**Guided program / exercise:** Replay a small in-memory canteen-account or inventory event history.

**Expected evidence:** Reconstructed state matches the expected result and replay does not resend a notification.

**Depth and pacing:** Core small replay exercise, architecture discussion for snapshots/concurrency. Avoid mandatory production database setup.


## Module 16: CQRS, Sagas, and Distributed Workflow Coordination

**Assessment plan:** One coding activity. Submit a small saga failure/compensation simulation; distinguish compensation from a perfect database rollback. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Pre-final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 16.1 CQRS

Separate command/write and query/read models; projections and stale reads; does not require event sourcing.


### 16.2 Consistency and UI design

Eventual consistency where chosen; pending/confirmed/failed states rather than assuming immediate agreement.


### 16.3 Saga concepts

Sequence of local transactions, compensating actions, irreversibility and business semantics.


### 16.4 Orchestration versus choreography

Coordinator-directed steps versus services reacting; ownership and failure visibility.


### 16.5 Workflow recovery

Timeouts, retries, duplicates, idempotent compensation and manual recovery.


### 16.6 Architecture fit

Direct calls for simple work; avoid a distributed ball of mud or hidden temporal coupling.


**Guided program / exercise:** Paper or local simulated order → reserve → confirm workflow with a deliberate failure.

**Expected evidence:** Explain the read model and show a compensating action without claiming global rollback.

**Depth and pacing:** Architecture walkthrough with a minimal simulation. CQRS/Sagas are covered, not promised as mastered enterprise implementations.


## Module 17: Observability, Security, and Production Resilience

**Assessment plan:** 10-item quiz. Diagnose a structured event timeline and choose a useful metric, correlation ID and validation boundary. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Pre-final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 17.1 Tracing an event

Event/correlation/causation IDs, structured logs, metrics and traces; find where an order stopped.


### 17.2 Operational signals

Throughput, processing latency, retry/error rates, queue depth and consumer lag.


### 17.3 OpenTelemetry introduction

Context propagation and traceparent across HTTP/messaging; sampling/PII caution; prepared trace diagram.


### 17.4 Security boundaries

Authenticate/authorize producers and consumers, broker/topic permissions, validate payloads, origin/source checks, tenant isolation, encryption and secret placement.


### 17.5 Resilience tools

Circuit breaker, bulkhead, rate limit, bounded queues, graceful shutdown; Opossum as an optional library example.


### 17.6 Maintenance practices

Dependency/version baseline, event documentation, compatibility, instrumentation overhead, incident/replay runbook.


**Guided program / exercise:** Follow a failed event through a structured log and repair a validation or retry policy.

**Expected evidence:** Locate the failure, explain the trusted boundary and propose a measurable recovery check.

**Depth and pacing:** Core log/security audit; distributed collectors and full dashboards are demonstrations, not mandatory infrastructure.


## Module 18: Integrated Solo Project Design and Architecture Checkpoint

**Assessment plan:** One coding activity. Submit one individual working feature, event-flow diagram and meaningful failure test; reuse an earlier checkpoint. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Pre-final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 18.1 Scope and requirements

Select campus order board, notifier, log processor or similar; user story and acceptance criteria.


### 18.2 Architecture artifacts

Event-flow diagram, state model, event contracts, error/cancel/cleanup paths and test plan.


### 18.3 Implementation tiers

Core: local JS/TS system; extension: one real-time/broker/projection feature. No requirement to implement every researched technology.


### 18.4 Capstone ideas from the reports

Kanban board, typed emitter package, chat/whiteboard, e-commerce workflow, bank/inventory replay, video/log pipeline and microservice logistics as comparison/advanced routes.


### 18.5 Delivery evidence

Runnable prototype, README/setup, known limitations, labeled simulations, source attribution and individual progress log.


**Guided program / exercise:** Plan and extend an individual project seeded from earlier activities.

**Expected evidence:** Demonstrate one complete event path and a failure path; identify remaining risks before Finals.

**Depth and pacing:** Core project integration. Multi-service logistics/payment infrastructure is an advanced blueprint, not compulsory solo scope.


## Module 19: Finals Review, Summative Preparation, and Mock Practical

**Assessment plan:** 10-item quiz. Complete a cumulative practical-reasoning quiz; guided repair rehearsal is ungraded and introduces no new infrastructure. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 19.1 Review map

Events, typing, runtime order, browser/Node differences, async failures and cleanup.


### 19.2 Practical rehearsal

Trace unfamiliar but small code, repair a broken handler, add a tested behavior.


### 19.3 Architecture recap

Choose appropriate patterns and explain limits rather than install new systems.


### 19.4 Assessment preparation

Rubric, normal/failure/recovery evidence and individual explanation; summative exam remains a separate slot.


**Guided program / exercise:** Individual mock practical on familiar technology and personal project risk review.

**Expected evidence:** A working repair, test evidence and a concise explanation of why it works.

**Depth and pacing:** Review only; no new advanced technology.


## Module 20: Applied knowledge for the mini-capstone defense

Complete the [20 applied items and two defense essays](modules/EDP_M20.md).

## Module 21: Mini-capstone announcement and solo project readiness

**Assessment plan:** One coding activity. Submit a reproducible solo-project preparation package and explain an independent change; actual final practical is separate. Other exercises in this module are guided practice or optional extensions, not additional graded submissions.

**Period:** Final. **Prerequisites:** Earlier modules; introduce any new syntax used by the starter.


### 21.1 Project verification

Launch from documented instructions; check dependencies, data fixtures and own event flows.


### 21.2 Failure and recovery rehearsal

Invalid payload, duplicate event, cancellation or disconnect as applicable; resource disposal.


### 21.3 Final walkthrough

Explain personal implementation, chosen patterns and unimplemented extensions honestly.


### 21.4 Submission preparation

Source files, README, test results, event diagram, limitations and reflection. Actual practical exam occurs in its institutional slot.


**Guided program / exercise:** Individual demo rehearsal and troubleshooting of the student’s own project.

**Expected evidence:** Reproducible individual submission with success/failure/cleanup evidence.

**Depth and pacing:** Preparation only; does not replace the final practical exam.


## Source-report coverage crosswalk

| Imported topic family | Where it is retained |
| --- | --- |
| JS/TS source M1 foundations and vocabulary | M01, reinforced in M07 |
| Source M2 runtime, lag, starvation, Node scheduling | M02, M10–M11 |
| Source M3 DOM/listeners/propagation/delegation/custom events/channels | M03, M05, M09 |
| Source M4 EventEmitter/helpers/subclassing/watchers/streams/shutdown | M04, M10, M17 |
| Source M5 promises/iteration/cancel/races/errors | M02, M05, M10 |
| Source M6 DOM types/event maps/generic emitter/unions/runtime validation | M01 setup, M06 in depth, M14 contracts |
| Source M7 Observer/PubSub/mediator/commands/state machines/RxJS/signals | M01, M07–M08 |
| Source M8 transports/guarantees/retries/outbox/ES/CQRS/sagas/observability | M09, M12–M17 |
| Source M9 framework connections | M07 comparison; core remains framework-independent |
| Source M10 testing/debugging | M11, reinforced in M18–M20 |
| Source M11 best practices and pitfalls | Every lifecycle/error section; consolidated in M13–M14 and M17 |
| Source M12 capstone, cheat sheets, practice prompts | M18–M20; per-module traces and references |
| Production report type-safe emitter and RxJS search | M06, M08 |
| Production report brokers, outbox, aggregate replay and saga | M12–M16 |
| Production report Testcontainers, OpenTelemetry, Opossum | M11/M17 as guided/advanced tooling |
| Production report logistics/driver/payment microservices | M18 advanced blueprint; not a mandatory individual deployment |
| Fundamentals report delivery, schemas, event storming, CloudEvents | M07, M12–M14 |
| Fundamentals report bank/inventory/chat/video/log project options | M15 and M18 project routes |
| Python event bus and asyncio examples | Optional language comparison only; no Python setup requirement |

## Technical qualifications carried into the lessons

- Event-driven programs may have synchronous handlers. Node emit is synchronous; returned listener values are ignored. Browser dispatch exception handling differs from ordinary Node listener calls.
- A producer does not universally avoid waiting: in-process synchronous dispatch waits for synchronous listeners. Brokered delivery changes the relationship; say which model is meant.
- Event-driven design does not universally require eventual consistency, immutability enforced by the runtime, a broker, or microservices.
- await yields the current async function; heavy synchronous CPU work still blocks its thread.
- V8, browser APIs and Node/libuv are distinct parts of the execution environment. Browser and Node queue rules are not one interchangeable diagram.
- TypeScript strict checks do not validate external payloads. Validate runtime boundaries separately.
- Exactly-once claims require defined scope; deduplication/idempotency does not magically create a global exactly-once system.
- A compensating saga action is a business recovery step, not necessarily a perfect rollback.
- Supplied AI examples remain untested references. Rewrite incomplete snippets and verify cancellation, reentrancy, errors, resource lifetimes and module format before calling them runnable starters.

## Primary references and verification state

| Area | References | State |
| --- | --- | --- |
| JS fundamentals and browser behavior | [MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide), [execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model), [events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) | Specific language/event pages inspected in earlier research; verify selected code during authoring |
| Promises and cancellation | [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises), [AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal) | Inspected previously |
| Node events and scheduling | [Events](https://nodejs.org/api/events.html), [event loop](https://nodejs.org/learn/asynchronous-work/event-loop-timers-and-nexttick), [process scheduling](https://nodejs.org/api/process.html#when-to-use-queuemicrotask-vs-processnexttick) | Relevant pages inspected; events and loop rechecked for this revision |
| Strict typing | [strict option](https://www.typescriptlang.org/tsconfig/strict.html), [narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) | strict inspected this revision; narrowing previously inspected |
| Node streams/testing | [Streams](https://nodejs.org/api/stream.html), [test runner](https://nodejs.org/api/test.html) | Stream reference retrieved this revision; test runner previously inspected; examples not executed |
| RxJS | [Official overview](https://rxjs.dev/guide/overview) | Client-rendered shell only through the research tool; exact operators and version need direct verification during authoring |
| Brokers | [RabbitMQ tutorials](https://www.rabbitmq.com/tutorials), [Kafka introduction](https://kafka.apache.org/intro/) | Index/introduction inspected this revision; no broker installed or lab validated |
| Event format | [CloudEvents](https://cloudevents.io/) | Overview inspected; exact specification/SDK usage needs follow-up |
| Architecture | [Event sourcing](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing), [CQRS](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs), [Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) | Article text retrieved this revision, with site authorization notices also present; not an implementation audit |
| Observability | [OpenTelemetry primer](https://opentelemetry.io/docs/concepts/observability-primer/) | Reference page retrieved; actual JS instrumentation/version setup remains to be verified |

RabbitMQ JavaScript clients, RxJS operators, Zod/Valibot, Opossum, Socket.IO, framework-specific APIs, schema registries and Testcontainers require targeted version/API checks before executable lessons. No unsupported package-version baseline is adopted from the reports.

## Tomorrow's authoring handoff

This document is the authoritative EDP topic sequence for the next writing session, superseding the previous refresher-heavy contents. Keep Day 1's basics compact and revisit syntax through small reminders thereafter. The goal is broad source-aligned EDP coverage with understandable programs—not claiming enterprise mastery from a short demonstration.

For each module write a preview and 2–4 measurable targets; detailed explanations with natural Taglish support; a meaningful analogy; exact files/setup commands; complete starter code; an output trace; expected failure/cleanup behavior; an independent modification; troubleshooting; and source links. Keep examples scoped by the depth labels above. Include a short glossary/cheat sheet. Use the alternating 10-item quiz/coding policy above; extra drills are optional and ungraded.

Summatives and periodicals need separate assessment documents. The solo final project should demonstrate a coherent subset of the course, with a reproducible setup, tests, event-flow diagram and honest limitations. Full lesson text, code execution, TypeScript checking, browser verification and final scheduling remain pending.

## Optional persistence connection to ADET

EDP remains JavaScript/TypeScript in the browser and Node.js. Do not make database installation a prerequisite for Prelim or core broker simulations. A shared campus-order domain can connect both courses, but assess different skills: EDP event flow/reliability, ADET mobile UI/API integration.

For M14/M18 extensions, use a Node API with MongoDB or MySQL/MariaDB from the chosen local stack. A browser or mobile client never receives database credentials. In-memory outbox examples illustrate failure windows but are not durable or transactionally atomic. A real SQL outbox needs the domain write and outbox insert in the same database transaction; a MongoDB variant needs a design matched to its deployment and transaction capabilities, verified before coding. Polling/retry examples need bounds, IDs and deduplication. Database writes do not automatically emit application events.

New detail to carry into each lesson: explicit environment (browser/Node), sync versus async dispatch, success trace, one failure trace, resource cleanup, and a clear stop point for the 60-minute version. Use sample/fake user data. Do not require Kafka, RabbitMQ, tracing infrastructure and two databases for one solo project.
