const budget = 50;
const total = 60;
if (budget >= total) {
  console.log("Order accepted");
} else {
  console.log("Need more budget");
}
const choice = "water";
switch (choice) {
  case "water": console.log("₱15"); break;
  case "juice": console.log("₱25"); break;
  default: console.log("Unavailable");
}
let sum = 0;
for (let i = 1; i <= 3; i++) { sum += i; }
console.log("Sum:", sum);
let remaining = 2;
while (remaining > 0) {
  console.log("Remaining:", remaining);
  remaining--;
}
for (const letter of "JS") { console.log(letter); }
