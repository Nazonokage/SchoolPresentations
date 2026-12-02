const form = document.querySelector("#score-form");
const input = document.querySelector("#score");
const message = document.querySelector("#message");
let savedScore = null;
form.addEventListener("submit", event => {
  event.preventDefault();
  const text = input.value.trim();
  const score = Number(text);
  if (text === "" || !Number.isFinite(score) || score < 0 || score > 100) {
    message.textContent = "Enter a score from 0 to 100.";
    return;
  }
  savedScore = score;
  message.textContent = `Saved: ${savedScore}`;
});
