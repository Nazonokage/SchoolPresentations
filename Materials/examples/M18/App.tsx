import { useState } from "react";
import { View, Text, Button, TextInput, FlatList } from "react-native";

// ---- Practice server: runs inside the app, so no network is needed. ----
// If EXPO_PUBLIC_API_URL is set, request() calls the real API instead.
const API_URL = process.env.EXPO_PUBLIC_API_URL;

type ApiResponse = { ok: boolean; status: number; json: () => Promise<unknown> };
type Task = { id: string; title: string; done: boolean };
type RequestOptions = { method?: string; body?: string; headers?: Record<string, string> };

let practiceTasks: Task[] = [];
let practiceNextId = 1;
let practiceServerUp = true;

// Flip the practice server off to rehearse a connection failure.
function setPracticeServerUp(isUp: boolean) {
  practiceServerUp = isUp;
}

async function request(path: string, options: RequestOptions = {}): Promise<ApiResponse> {
  if (API_URL) return fetch(API_URL + path, options);
  if (!practiceServerUp) throw new Error("Network request failed");
  const method = options.method ?? "GET";
  const reply = (status: number, body?: unknown): ApiResponse => ({
    ok: status >= 200 && status < 300,
    status,
    json: async () => body,
  });
  if (path === "/tasks" && method === "GET") return reply(200, practiceTasks);
  if (path === "/tasks" && method === "POST") {
    const title = String(JSON.parse(options.body ?? "{}").title ?? "").trim();
    if (title === "") return reply(422, { error: "title is required" });
    const task: Task = { id: String(practiceNextId++), title, done: false };
    practiceTasks = [...practiceTasks, task];
    return reply(201, task);
  }
  const id = path.split("/")[2];
  const found = practiceTasks.find((task) => task.id === id);
  if (!found) return reply(404, { error: "not found" });
  if (method === "PATCH") {
    const changes = JSON.parse(options.body ?? "{}");
    practiceTasks = practiceTasks.map((task) => (task.id === id ? { ...task, ...changes } : task));
    return reply(200, { ...found, ...changes });
  }
  if (method === "DELETE") {
    practiceTasks = practiceTasks.filter((task) => task.id !== id);
    return reply(204);
  }
  return reply(405, { error: "method not allowed" });
}

export default function App() {
  const [onlyUnfinished, setOnlyUnfinished] = useState(false);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState("");
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  const [serverUp, setServerUp] = useState(true); // used by the practice server only

  async function callApi(method: "GET" | "POST" | "PATCH" | "DELETE", id = "") {
    setBusy(true);
    try {
      if (method !== "GET") {
        const response = await request("/tasks" + (id ? "/" + id : ""), {
          method,
          headers: { "Content-Type": "application/json" },
          body:
            method === "DELETE"
              ? undefined
              : JSON.stringify(method === "POST" ? { title } : { done: true }),
        });
        if (!response.ok) throw new Error("HTTP " + response.status);
        if (method === "POST") setTitle("");
      }
      const reload = await request("/tasks");
      if (!reload.ok) throw new Error("Reload failed");
      const list: unknown = await reload.json();
      if (
        !Array.isArray(list) ||
        !list.every(
          (row) =>
            typeof row?.id === "string" &&
            typeof row.title === "string" &&
            typeof row.done === "boolean",
        )
      ) {
        throw new Error("Invalid record");
      }
      setTasks(list);
      setMessage("Loaded " + list.length);
    } catch (error) {
      // A failed request leaves the existing list on screen
      setMessage(String(error));
    } finally {
      setBusy(false);
    }
  }

  function toggleServer() {
    setPracticeServerUp(!serverUp);
    setServerUp(!serverUp);
  }

  // Derived value: the screen filters; the backend still owns the records
  const visibleTasks = onlyUnfinished ? tasks.filter((task) => !task.done) : tasks;

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <TextInput value={title} onChangeText={setTitle} placeholder="Task title" />
      <Button disabled={busy} title="Add" onPress={() => callApi("POST")} />
      <Button disabled={busy} title="Refresh" onPress={() => callApi("GET")} />
      <Button title={serverUp ? "Stop practice server" : "Start practice server"} onPress={toggleServer} />
      <Text>{message}</Text>
      <Button
        title={onlyUnfinished ? "Show all" : "Show unfinished"}
        onPress={() => setOnlyUnfinished(!onlyUnfinished)}
      />
      <FlatList
        data={visibleTasks}
        keyExtractor={(task) => task.id}
        renderItem={({ item }) => (
          <View>
            <Text>
              {item.title} {item.done ? "✓" : ""}
            </Text>
            <Button disabled={busy} title="Finish" onPress={() => callApi("PATCH", item.id)} />
            <Button disabled={busy} title="Delete" onPress={() => callApi("DELETE", item.id)} />
          </View>
        )}
      />
    </View>
  );
}
