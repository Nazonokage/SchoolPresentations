const items = [
  { name: "Rice", price: 25, quantity: 2 },
  { name: "Water", price: 15, quantity: 1 }
];
function calculateOrderTotal(orderItems) {
  let total = 0;
  for (const item of orderItems) {
    total += item.price * item.quantity;
  }
  return total;
}
console.log(items[0].name, items.length);
console.log("Total:", calculateOrderTotal(items));
items.push({ name: "Banana", price: 10, quantity: 1 });
console.log("Updated:", calculateOrderTotal(items));
items[0].quantity = 1;
console.log("Changed:", calculateOrderTotal(items));
console.log(Array.isArray(items));
