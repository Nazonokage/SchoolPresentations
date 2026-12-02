const handle = setTimeout(() => {
  console.log("This should not appear");
}, 20);
clearTimeout(handle);
console.log("Cancelled");