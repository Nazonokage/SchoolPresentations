const form = document.querySelector("#order-form");
const quantity = document.querySelector("#quantity");
const message = document.querySelector("#message");
quantity.addEventListener("input", () => {
  message.textContent = `Quantity text: ${quantity.value}`;
});
form.addEventListener("submit", event => {
  event.preventDefault();
  const text = quantity.value.trim();
  const amount = Number(text);
  if (text === "" || !Number.isFinite(amount) || amount <= 0) {
    message.textContent = "Enter a positive quantity.";
    return;
  }
  message.textContent = `Total: ₱${amount * 25}`;
});
