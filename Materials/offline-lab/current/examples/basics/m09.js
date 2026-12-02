const heading = document.querySelector("#heading");
const message = document.querySelector("#message");
if (heading !== null && message !== null) {
  heading.textContent = "JavaScript is connected";
  message.textContent = "The DOM update worked.";
  message.classList.add("ready");
} else {
  console.error("Check the HTML ids.");
}
