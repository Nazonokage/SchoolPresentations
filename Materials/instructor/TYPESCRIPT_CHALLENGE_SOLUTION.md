# TypeScript toggleTask reference

Use with the post-Prelim TypeScript starter guide. Add this after Task and formatTask in index.ts. Accept equivalent solutions that preserve the original object.

```typescript
function toggleTask(task: Task): Task {
  return { ...task, done: !task.done };
}

const toggled = toggleTask(firstTask);
const toggledAgain = toggleTask(toggled);
console.log(formatTask(firstTask));
console.log(formatTask(toggled));
console.log(formatTask(toggledAgain));
console.log(firstTask.done === undefined);
console.log(toggled !== firstTask);
```

Expected additional output:

```text
[TODO] Run first TypeScript file
[DONE] Run first TypeScript file
[TODO] Run first TypeScript file
true
true
```

Object spread creates a shallow copy, then the explicit done property replaces the copied value. The logical negation treats undefined as falsy, so the first toggle becomes true. Neither call changes its input object. Nested objects would require a separate copying decision; this Task has only primitive fields.
