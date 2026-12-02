// Run with: node declarations.js
var oldScore = 1;
var oldScore = 2;
let score = 1;
score = 2;
const passingScore = 75;
console.log("Bindings:", oldScore, score, passingScore);

function showScope() {
  if (true) {
    var functionScoped = "var stays in the function";
    let blockScoped = "let stays in the block";
    const alsoBlockScoped = "const stays in the block";
    console.log("Inside:", blockScoped, alsoBlockScoped);
  }
  console.log("Outside block:", functionScoped);
  try { console.log(blockScoped); }
  catch (error) { console.log("Block scope:", error.name); }
}
showScope();

function showHoisting() {
  console.log("Before var assignment:", earlierVar);
  var earlierVar = 10;
  try { console.log(laterLet); }
  catch (error) { console.log("let temporal dead zone:", error.name); }
  let laterLet = 20;
  try { console.log(laterConst); }
  catch (error) { console.log("const temporal dead zone:", error.name); }
  const laterConst = 30;
  console.log("After declarations:", earlierVar, laterLet, laterConst);
}
showHoisting();

const student = { name: "Alex" };
student.name = "Sam";
console.log("Object property:", student.name);
try { student = { name: "Mika" }; }
catch (error) { console.log("const reassignment:", error.name); }
