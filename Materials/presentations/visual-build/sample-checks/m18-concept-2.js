const text = "2";
const quantity = Number(text);
if (Number.isInteger(quantity) && quantity > 0) {
  console.log("Accept", quantity);
}