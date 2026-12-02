function calculateTotal(price, quantity = 1) {
  return price * quantity;
}
const formatTotal = amount => `₱${amount}`;
console.log(formatTotal(calculateTotal(25, 3)));
console.log(calculateTotal(25));
const label = "Order";
function showMessage() { console.log(label); }
function runAction(action) { action(); }
runAction(showMessage);
let count = 0;
function increase() { count += 1; }
increase();
increase();
console.log("Count:", count);
if (true) {
  const localMessage = "Inside block";
  console.log(localMessage);
}
