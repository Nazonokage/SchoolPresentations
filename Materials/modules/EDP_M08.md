# EDP Module 08: TypeScript Arrays, Objects and Narrowing

[Module index](README.md) · [Current setup](../examples/basics/README.md) · [HTML deck](../presentations/EDP_M08.html)

**Period:** Midterm · **Meeting:** 60–90 minutes · **Assessment:** Coding activity

## A. Lesson preview

Describe arrays, tuples and object shapes. Introduce optional properties, union types and narrowing, then return an updated copy of a task.

### Learning targets

1. Explain arrays and tuples using a small example.
2. Run the supplied program and predict its observed behavior.
3. Make and explain one independent change.

**Prerequisites:** Earlier modules in the revised basics sequence. M06 begins the TypeScript bridge; M09 begins the browser/DOM unit. Node.js is already installed on all lab PCs. TypeScript packages need separate preparation.

**Pacing:** 5 minutes recap, 25 explanation and tracing, 15 guided practice, 10 assessment and 5 feedback. For coding meetings use 15 explanation and 30 coding. Add guided practice and feedback for a 90-minute meeting.

## B. Main lesson

### Arrays and tuples

string[] describes an array of strings. A tuple such as [string, number] describes expected positions. These are compile-time descriptions; an array does not become frozen at runtime.

### Object shapes

An interface or type alias can describe the properties of an object. A question mark marks an optional property. Reading an optional done property may produce undefined.

### Union types and narrowing

A string | number union allows either type. Test typeof before using methods that belong to just one of them. The runtime condition remains in emitted JavaScript.

### Returning an updated copy

Object spread copies this task before changing done. Negating an omitted done value produces true. This is a shallow copy, which is enough for these primitive properties.

## C. Guided program

From examples/basics, run `npm run check`, then `npm run build`, then `node dist/m08.js`. After installing tsx, `npx tsx m08.ts` is the quick execution route; it does not replace the check.

[Complete source](../examples/basics/m08.ts)

```typescript
interface Task8 {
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
console.log(label8("task-1"), label8(42));
```

### Expected behavior

```text
2 95
true true
TASK-1 42
```

### Common mistake and repair

An interface describes expected data; it does not validate arbitrary external input at runtime. An optional property is not guaranteed to be present.

### Guided practice

Create a Task interface and a toggleTask function. Toggle twice, show that the original object is unchanged, and independently add an optional category property. Explain a union-type check.

## D. Assessment and wrap-up

### Coding activity

Create a Task interface and a toggleTask function. Toggle twice, show that the original object is unchanged, and independently add an optional category property. Explain a union-type check.

Suggested coding rubric: required behavior 4, invalid/boundary behavior 2, independent change and explanation 2, runnable files and readable code 2.

Guided practice is ungraded. Use one planned assessment per lesson. Summative and periodical exams retain separate slots. Explain the event path or calculation before adding complexity.

## Sources

[MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [MDN DOM events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events) · [EventTarget](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) · [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
