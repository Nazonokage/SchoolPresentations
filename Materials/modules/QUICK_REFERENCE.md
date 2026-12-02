# EDP basics quick reference

[Module index](README.md) · [TypeScript starter guide](TYPESCRIPT_STARTER_GUIDE.md)

| Term | Meaning |
| --- | --- |
| var | Function-scoped declaration in a function; recognizes older code |
| let | Block-scoped binding that can be reassigned |
| const | Block-scoped binding that cannot be reassigned; its object/array contents may still change |
| typeof | Inspects a value's type, with historical quirks such as typeof null returning object |
| Parameter / argument | Name in the function definition / value supplied by a call |
| Return value | Result supplied to a function's caller |
| Scope | Region where a name can be accessed |
| Array | Ordered collection with zero-based indexes |
| Object | Collection of named properties |
| TypeScript | JavaScript with static descriptions and checks of expected types |
| Type inference | Deducing a type from context or an initial value |
| Union / narrowing | Allowed alternative types / reducing those alternatives through a check |
| DOM | Browser representation of document elements |
| Event | Signal dispatched when something happens, such as click, load or keydown |
| Event listener | Function registered to react to a specified event |
| Event object | Details about the occurrence; properties depend on event type |
| target / currentTarget | Originating element / element whose listener is currently executing |
| Event loop | Host coordination of queued work after current synchronous work; microtasks and rendering also affect scheduling |
| preventDefault | Cancels a cancelable default action |
| Bubbling | An event propagating from the target through ancestors when supported |
| Delegation | Using a parent listener to handle relevant child interactions |
| State / render | Stored application data / displaying that data |
| Timer handle | Reference used to cancel a pending timeout or interval |

JavaScript supports event-driven programs, while ordinary statements execute sequentially. A registered callback is a function reference. Callbacks are not automatically asynchronous, and script-dispatched DOM events can run synchronously.

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [DOM listeners](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) · [Execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
