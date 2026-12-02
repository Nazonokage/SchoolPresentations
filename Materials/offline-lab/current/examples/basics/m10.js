const button = document.querySelector("#increase");
const message = document.querySelector("#message");
let count = 0;
function increase(event) {
  count += 1;
  message.textContent = `Count: ${count}`;
  console.log(event.type);
}
if (button !== null && message !== null) {
  button.addEventListener("click", increase);
}
