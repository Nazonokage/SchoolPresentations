function acceptScore(score) {
  if (score < 0 || score > 100) {
    return "Invalid score";
  }
  return "Saved: " + score;
}
console.log(acceptScore(101));