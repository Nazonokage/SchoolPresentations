const orders = [{ quantity: 2 }, { quantity: 1 }];
let total = 0;
for (const order of orders) {
  total += order.quantity * 25;
}
console.log(total);