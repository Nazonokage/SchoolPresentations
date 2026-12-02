const countButton = document.querySelector("#count");
const stopButton = document.querySelector("#stop");
const onceButton = document.querySelector("#once");
const message = document.querySelector("#message");
let count = 0;
function increase() {
  count += 1;
  message.textContent = `Count: ${count}`;
}
countButton.addEventListener("click", increase);
stopButton.addEventListener("click", () => {
  countButton.removeEventListener("click", increase);
});
onceButton.addEventListener("click", () => {
  message.textContent = "Welcome shown once";
}, { once: true });
