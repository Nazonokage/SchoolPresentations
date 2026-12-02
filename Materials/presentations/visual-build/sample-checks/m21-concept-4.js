const cases = [2, 0, -1, 1.5];
for (const value of cases) {
  const valid = Number.isInteger(value)
    && value > 0;
  console.log(value, valid);
}