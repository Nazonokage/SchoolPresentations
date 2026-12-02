console.log("A: start");
const cancelled = setTimeout(() => {
  console.log("This should not appear");
}, 50);
clearTimeout(cancelled);
setTimeout(() => {
  console.log("B: timer callback");
}, 20);
console.log("C: end");
