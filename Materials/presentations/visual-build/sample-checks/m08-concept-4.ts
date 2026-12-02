export {};
const original = { title: "Practice", done: false };
const changed = {
  ...original,
  done: !original.done
};
console.log(original.done, changed.done);