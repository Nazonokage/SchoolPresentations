const form = document.querySelector("#task-form");
const input = document.querySelector("#title");
const list = document.querySelector("#tasks");
let tasks = [];
let nextId = 1;
function render() {
  list.replaceChildren();
  for (const task of tasks) {
    const row = document.createElement("li");
    const remove = document.createElement("button");
    row.append(document.createTextNode(task.title + " "));
    remove.textContent = "Remove";
    remove.type = "button";
    remove.addEventListener("click", () => {
      tasks = tasks.filter(item => item.id !== task.id);
      render();
    });
    row.append(remove);
    list.append(row);
  }
}
form.addEventListener("submit", event => {
  event.preventDefault();
  const title = input.value.trim();
  if (title === "") return;
  tasks.push({ id: nextId++, title });
  input.value = "";
  render();
});
