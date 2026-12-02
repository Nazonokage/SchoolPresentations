let count = 0;
const handle = setInterval(() => {
  count += 1;
  console.log(count);
  if (count === 3) clearInterval(handle);
}, 20);