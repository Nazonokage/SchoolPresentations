import { useState } from "react";
import { View, Text, Button } from "react-native";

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
  const [message, setMessage] = useState("Tap Load");
  const [serverUp, setServerUp] = useState(true); // used by the practice server only

  async function load() {
    setMessage("Loading…");
    try {
      const response = await request("/tasks");
      // fetch only fails on a network problem, so check the status ourselves
      if (!response.ok) throw new Error("HTTP " + response.status);
      const rows: unknown = await response.json();
      if (!Array.isArray(rows) || !rows.every((row) => typeof row?.title === "string")) {
        throw new Error("Invalid list");
      }
      setMessage(rows.map((row) => row.title).join(", ") || "No tasks yet");
    } catch (error) {
      setMessage(String(error));
    }
  }

  async function addSample() {
    try {
      const response = await request("/tasks", {
        method: "POST",
        body: JSON.stringify({ title: "Library visit" }),
      });
      setMessage(response.ok ? "Added. Tap Load again." : "HTTP " + response.status);
    } catch (error) {
      setMessage(String(error));
    }
  }

  function toggleServer() {
    setPracticeServerUp(!serverUp);
    setServerUp(!serverUp);
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <Button title="Load campus tasks" onPress={load} />
      <Button title="Add sample task" onPress={addSample} />
      <Button title={serverUp ? "Stop practice server" : "Start practice server"} onPress={toggleServer} />
      <Text>{message}</Text>
    </View>
  );
}
