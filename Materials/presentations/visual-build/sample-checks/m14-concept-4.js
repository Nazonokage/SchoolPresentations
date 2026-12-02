let tasks = [
  { id: 1, title: "Read" },
  { id: 2, title: "Practice" }
];
tasks = tasks.filter(task => task.id !== 1);
console.log(tasks[0].title);