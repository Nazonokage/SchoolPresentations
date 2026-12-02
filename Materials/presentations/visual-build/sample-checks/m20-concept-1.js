const text = "2";
const quantity = Number(text);
const orders = [];
if (Number.isInteger(quantity) && quantity > 0) {
  orders.push({ id: 1, quantity });
}
console.log(orders.length);