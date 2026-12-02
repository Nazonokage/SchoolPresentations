let learnerName = "Alex";
let lessonsCompleted = 1; // Inferred as number.
let isReady = true;
const topics = ["Types", "Interfaces", "Functions"];
const scorePair = ["Quiz 1", 95];
const firstTask = {
    id: 1,
    title: "Run first TypeScript file"
};
function formatTask(task) {
    const status = task.done ? "DONE" : "TODO";
    return `[${status}] ${task.title}`;
}
function printId(id) {
    if (typeof id === "string") {
        console.log(id.toUpperCase());
    }
    else {
        console.log(id.toFixed(0));
    }
}
console.log(learnerName, lessonsCompleted, isReady);
console.log(topics.join(", "));
console.log(scorePair[0], scorePair[1]);
console.log(formatTask(firstTask));
printId("task-1");
printId(42);
export {};
// Challenge: add toggleTask(task: Task): Task without changing the original.
// Log both the original and the returned task, then toggle the result again.
