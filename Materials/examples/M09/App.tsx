import { useState } from "react";
import { View, Text, Button, TextInput } from "react-native";
import AsyncStorage from "@react-native-async-storage/async-storage";

const DRAFT_KEY = "campus.draft";

export default function App() {
  const [draft, setDraft] = useState("");
  const [message, setMessage] = useState("");

  async function saveDraft() {
    try {
      await AsyncStorage.setItem(DRAFT_KEY, draft);
      setMessage("Saved on device");
    } catch (error) {
      setMessage(String(error));
    }
  }

  async function restoreDraft() {
    try {
      // A missing key gives null, so we fall back to an empty string
      const saved = await AsyncStorage.getItem(DRAFT_KEY);
      setDraft(saved ?? "");
      setMessage(saved === null ? "Nothing saved yet" : "Restored");
    } catch (error) {
      setMessage(String(error));
    }
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <TextInput placeholder="Draft" value={draft} onChangeText={setDraft} />
      <Button title="Save draft" onPress={saveDraft} />
      <Button title="Restore draft" onPress={restoreDraft} />
      <Text>{message}</Text>
    </View>
  );
}
