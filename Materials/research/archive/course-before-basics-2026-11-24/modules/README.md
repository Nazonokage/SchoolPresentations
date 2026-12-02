# EDP teaching module index

**Current Prelim sequence, revised 24 November 2026:** five lessons on JavaScript fundamentals. Start with [the Prelim setup](../examples/prelims/README.md). TypeScript and deeper event-driven work follow later using [the bridge and contents](../EDP_compiled%20contents.md).

## Prelims

| Module | Lesson | Assessment |
| --- | --- | --- |
| 01 | [Running JavaScript, Variables and Data Types](EDP_M01.md) | 10-item quiz |
| 02 | [Arithmetic and Other Operators](EDP_M02.md) | Coding activity |
| 03 | [Control Structures and Loops](EDP_M03.md) | 10-item quiz |
| 04 | [Functions, Parameters, Return Values and Scope](EDP_M04.md) | Coding activity |
| 05 | [Arrays and Objects with a DOM and Events Preview](EDP_M05.md) | 10-item quiz |

M05's DOM and listener preview is optional orientation and excluded from its quiz. Keep one assessment per lesson and separate summative/periodical exam slots.

## Later authored material

The following lessons retain the earlier event-driven content. Their prerequisites need the TypeScript/browser-event bridge before use. The old Prelim event lessons remain [in the archive](../research/archive/prelims-before-2026-11-24/INDEX.md).

| Module | Lesson | Period | Assessment |
| --- | --- | --- | --- |
| 06 | [Module 6: Type-Safe Event Systems in TypeScript](EDP_M06.md) | Midterm | Coding activity |
| 07 | [Module 7: Core Patterns, State Machines, and Framework Connections](EDP_M07.md) | Midterm | 10-item quiz |
| 08 | [Module 8: Reactive Programming and RxJS Streams](EDP_M08.md) | Midterm | Coding activity |
| 09 | [Module 9: Client–Server Real-Time Events and Messaging Channels](EDP_M09.md) | Midterm | 10-item quiz |
| 10 | [Module 10: Streams, Backpressure, Workers, and Background Work](EDP_M10.md) | Midterm | Coding activity |
| 11 | [Module 11: Testing and Debugging Event-Driven Programs](EDP_M11.md) | Midterm | 10-item quiz |
| 12 | [Module 12: Distributed Messaging, Brokers, and Event Streaming](EDP_M12.md) | Pre-final | Coding activity |
| 13 | [Module 13: Delivery Guarantees, Ordering, and Reliable Consumers](EDP_M13.md) | Pre-final | 10-item quiz |
| 14 | [Module 14: Reliable Publication, Outbox/Inbox, and Event Contracts](EDP_M14.md) | Pre-final | Coding activity |
| 15 | [Module 15: Event Sourcing, Replay, and Read Projections](EDP_M15.md) | Pre-final | 10-item quiz |
| 16 | [Module 16: CQRS, Sagas, and Distributed Workflow Coordination](EDP_M16.md) | Pre-final | Coding activity |
| 17 | [Module 17: Observability, Security, and Production Resilience](EDP_M17.md) | Pre-final | 10-item quiz |
| 18 | [Module 18: Integrated Solo Project Design and Architecture Checkpoint](EDP_M18.md) | Pre-final | Coding activity |
| 19 | [Module 19: Finals Review, Summative Preparation, and Mock Practical](EDP_M19.md) | Finals | 10-item quiz |
| 20 | [M20 · Applied knowledge for the mini-capstone defense](EDP_M20.md) | Finals | Quiz + essays |
| 21 | [M21 · Mini-capstone announcement and solo project readiness](EDP_M21.md) | Finals | Solo mini-capstone |

[Instructor guide](../instructor/TEACHING_GUIDE.md) · [Answers](../instructor/ANSWER_KEY.md) · [Quick reference](QUICK_REFERENCE.md)

## Computer lab and TypeScript bridge

All computer-lab PCs already have Node.js installed. Use `node` as the main Prelim execution route, and a browser for the HTML/DOM preview. TypeScript packages still need separate preparation.

[TypeScript starter guide for after Prelims](TYPESCRIPT_STARTER_GUIDE.md) covers setup, inference, types, tuples, interfaces, typed functions, narrowing, checking, compiling and the toggleTask challenge.
