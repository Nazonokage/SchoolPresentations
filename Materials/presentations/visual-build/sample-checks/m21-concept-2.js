function validQuantity(value) {
  return Number.isInteger(value) && value > 0;
}
console.log(validQuantity(2));
console.log(validQuantity(-1));