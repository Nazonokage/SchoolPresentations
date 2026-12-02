"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
function label(id) {
    if (typeof id === "string") {
        return id.toUpperCase();
    }
    return id.toFixed(0);
}
console.log(label("task-1"));
