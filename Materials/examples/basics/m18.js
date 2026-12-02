const form = document.querySelector("#order-form");
const input = document.querySelector("#quantity");
const list = document.querySelector("#orders");
const message = document.querySelector("#message");
let orders = [];
let nextId = 1;
function total() {
  let sum = 0;
  for (const order of orders) sum += order.quantity * 25;
  return sum;
}
function render() {
  list.replaceChildren();
  for (const order of orders) {
    const row = document.createElement("li");
    row.textContent = `Order ${order.id}: ${order.quantity} item(s)`;
    list.append(row);
  }
  message.textContent = `Orders: ${orders.length}. Total: ₱${total()}`;
}
form.addEventListener("submit", event => {
  event.preventDefault();
  const text = input.value.trim();
  const quantity = Number(text);
  if (text === "" || !Number.isInteger(quantity) || quantity <= 0) {
    message.textContent = "Enter a positive whole quantity.";
    return;
  }
  orders.push({ id: nextId++, quantity });
  input.value = "";
  render();
});
render();
