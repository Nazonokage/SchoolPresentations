const input = document.querySelector("#key-input");
const button = document.querySelector("#inspect");
const message = document.querySelector("#message");
input.addEventListener("keydown", event => {
  message.textContent = `Key: ${event.key}`;
});
button.addEventListener("click", event => {
  message.textContent = `Target: ${event.target.id}; listener: ${event.currentTarget.id}`;
  console.log(event.type, event.clientX, event.clientY);
});
