import { useState } from "react";
import { View, Text, Button } from "react-native";
import * as SecureStore from "expo-secure-store";

const SESSION_KEY = "demoActor";
const RECORD_OWNER = "ben"; // who owns the record in this model

type Action = "login" | "read" | "logout";

export default function App() {
  const [message, setMessage] = useState("Signed out");

  async function runAction(action: Action) {
    try {
      if (action === "login") await SecureStore.setItemAsync(SESSION_KEY, "ana");
      if (action === "logout") await SecureStore.deleteItemAsync(SESSION_KEY);
      const actor = await SecureStore.getItemAsync(SESSION_KEY);
      if (action === "read") {
        if (actor === null) setMessage("Sign in first (not authenticated)");
        else if (actor === RECORD_OWNER) setMessage("Record opened");
        else setMessage("Denied: " + RECORD_OWNER + " owns this record (not authorized)");
      } else {
        setMessage(actor ?? "Signed out");
      }
    } catch (error) {
      setMessage(String(error));
    }
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <Text>Local session model</Text>
      <Button title="login" onPress={() => runAction("login")} />
      <Button title="read" onPress={() => runAction("read")} />
      <Button title="logout" onPress={() => runAction("logout")} />
      <Text>{message}</Text>
    </View>
  );
}
