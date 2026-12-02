import { useState } from "react";
import { View, Text, Button, TextInput } from "react-native";

// The fixed version. The practice below removes trim() on a separate copy.
function checkTitle(text: string) {
  return text.trim() ? "Accepted" : "Rejected";
}

export default function App() {
  const [input, setInput] = useState("");
  const [message, setMessage] = useState("");

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <TextInput placeholder="Task" value={input} onChangeText={setInput} />
      {/* Pass a function, do not call it while rendering */}
      <Button title="Check" onPress={() => setMessage(checkTitle(input))} />
      <Text>{message}</Text>
    </View>
  );
}
