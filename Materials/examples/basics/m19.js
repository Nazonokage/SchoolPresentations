function calculateTotal(price, quantity) {
  return price * quantity;
}
function calculateChange(budget, total) {
  return budget - total;
}
const quantityText = "3";
const quantity = Number(quantityText);
const total = calculateTotal(25, quantity);
console.log("Total:", total);
console.log("Change:", calculateChange(100, total));
