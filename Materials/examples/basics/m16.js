const list = document.querySelector("#items");
const add = document.querySelector("#add");
const message = document.querySelector("#message");
let nextId = 1;
add.addEventListener("click", () => {
  const row = document.createElement("li");
  const button = document.createElement("button");
  const label = document.createElement("span");
  button.type = "button";
  button.dataset.id = String(nextId++);
  label.textContent = "Remove item " + button.dataset.id;
  button.append(label);
  row.append(button);
  list.append(row);
});
list.addEventListener("click", event => {
  if (!(event.target instanceof Element)) return;
  const button = event.target.closest("button[data-id]");
  if (button === null || !list.contains(button)) return;
  message.textContent = `Removed: ${button.dataset.id}`;
  button.closest("li").remove();
});
