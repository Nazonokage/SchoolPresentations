import { useState } from "react";
import { View, Text, Button } from "react-native";
import {
  QueryClient,
  QueryClientProvider,
  useMutation,
  useQuery,
  useQueryClient,
} from "@tanstack/react-query";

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

// retry: false so a failed load shows an error immediately in class
const client = new QueryClient({ defaultOptions: { queries: { retry: false } } });

function TaskCount() {
  const cache = useQueryClient();
  const [serverUp, setServerUp] = useState(true); // used by the practice server only

  const count = useQuery({
    queryKey: ["tasks"],
    queryFn: async () => {
      const response = await request("/tasks");
      if (!response.ok) throw new Error("Load failed");
      const rows: unknown = await response.json();
      if (!Array.isArray(rows)) throw new Error("Expected a list");
      return rows.length;
    },
  });

  const addVisit = useMutation({
    mutationFn: async () => {
      const response = await request("/tasks", {
        method: "POST",
        body: JSON.stringify({ title: "Library visit" }),
      });
      if (!response.ok) throw new Error("Save failed");
    },
    // Only after a successful save: mark the cached count as old and fetch again
    onSuccess: () => cache.invalidateQueries({ queryKey: ["tasks"] }),
  });

  function toggleServer() {
    setPracticeServerUp(!serverUp);
    setServerUp(!serverUp);
  }

  const label = count.isPending
    ? "Loading"
    : count.isError
      ? "Cannot load" + (count.data !== undefined ? " (last known count: " + count.data + ")" : "")
      : "Server count: " + count.data;

  return (
    <View style={{ gap: 12 }}>
      <Text>{label}</Text>
      <Button disabled={addVisit.isPending} title="Add visit" onPress={() => addVisit.mutate()} />
      <Button title={serverUp ? "Stop practice server" : "Start practice server"} onPress={toggleServer} />
      {addVisit.isError && <Text>Save failed. Check the server before retrying.</Text>}
    </View>
  );
}

export default function App() {
  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60 }}>
      <QueryClientProvider client={client}>
        <TaskCount />
      </QueryClientProvider>
    </View>
  );
}
