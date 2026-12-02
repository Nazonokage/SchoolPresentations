const items = [
  { name: "Rice", price: 25, quantity: 2 },
  { name: "Water", price: 15, quantity: 1 }
];
function calculateOrderTotal(orderItems) {
  let total = 0;
  for (const item of orderItems) { total += item.price * item.quantity; }
  return total;
}
const button = document.querySelector("#show-order");
const message = document.querySelector("#message");
let clicks = 0;
function showOrder(event) {
  clicks += 1;
  message.textContent = `Total: ₱${calculateOrderTotal(items)}. Clicks: ${clicks}`;
  console.log(event.type, event.currentTarget.id);
}
if (button !== null && message !== null) {
  button.addEventListener("click", showOrder);
} else {
  console.error("Check the button and paragraph ids in the HTML.");
}
