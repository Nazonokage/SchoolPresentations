"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const topics8 = ["Types", "Functions"];
const score8 = ["Quiz", 95];
const first8 = { id: 1, title: "Practice" };
function toggle8(task) {
    return { ...task, done: !task.done };
}
function label8(id) {
    return typeof id === "string" ? id.toUpperCase() : id.toFixed(0);
}
const changed8 = toggle8(first8);
console.log(topics8.length, score8[1]);
console.log(first8.done === undefined, changed8.done);
console.log(label8("task-1"), label8(42));
