function isValid(score) {
  return Number.isFinite(score)
    && score >= 0 && score <= 100;
}
console.log(isValid(0), isValid(101));