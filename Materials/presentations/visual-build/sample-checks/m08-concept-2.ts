export {};
interface Task {
  title: string;
  done?: boolean;
}
const task: Task = { title: "Practice" };
console.log(task.done === undefined);