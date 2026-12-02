function total(orders) {
  let sum = 0;
  for (const order of orders) {
    sum += order.quantity * 25;
  }
  return sum;
}
console.log(total([{ quantity: 2 }]));