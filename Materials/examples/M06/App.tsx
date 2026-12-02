import { useState } from "react";
import { View, Text, Button, TextInput, FlatList } from "react-native";

type Task = { id: number; title: string; done: boolean };

export default function App() {
  const [tasks, setTasks] = useState<Task[]>([
    { id: 1, title: "Library", done: false },
    { id: 2, title: "Clinic", done: false },
  ]);
  const [query, setQuery] = useState("");
  const [draft, setDraft] = useState("");
  const [editingId, setEditingId] = useState<number | null>(null);

  // Derived value: computed from tasks and query, never stored separately
  const visibleTasks = tasks.filter((task) =>
    task.title.toLowerCase().includes(query.toLowerCase()),
  );

  function saveDraft() {
    const title = draft.trim();
    if (title === "") return;
    if (editingId === null) {
      // New record: its ID comes from the data, not from the screen position
      const nextId = Math.max(0, ...tasks.map((task) => task.id)) + 1;
      setTasks((current) => [...current, { id: nextId, title, done: false }]);
    } else {
      setTasks((current) =>
        current.map((task) => (task.id === editingId ? { ...task, title } : task)),
      );
    }
    setEditingId(null);
    setDraft("");
  }

  function toggleDone(id: number) {
    // map copies the array and replaces only the matching record
    setTasks((current) =>
      current.map((task) => (task.id === id ? { ...task, done: !task.done } : task)),
    );
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <TextInput placeholder="Filter campus tasks" value={query} onChangeText={setQuery} />
      <TextInput
        accessibilityLabel="Task title"
        placeholder="New or edited title"
        value={draft}
        onChangeText={setDraft}
      />
      <Button
        title={editingId === null ? "Add task" : "Save edit"}
        disabled={draft.trim() === ""}
        onPress={saveDraft}
      />
      <Text>
        Showing {visibleTasks.length} of {tasks.length}
      </Text>
      <FlatList
        data={visibleTasks}
        keyExtractor={(task) => String(task.id)}
        ListEmptyComponent={<Text>No matches</Text>}
        renderItem={({ item }) => (
          <View>
            <Button
              title={item.title + (item.done ? " ✓" : "")}
              onPress={() => toggleDone(item.id)}
            />
            <Button
              title={"Edit " + item.title}
              onPress={() => {
                setEditingId(item.id);
                setDraft(item.title);
              }}
            />
          </View>
        )}
      />
    </View>
  );
}
