import { useState } from "react";
import { View, Text, Button, Share, Linking } from "react-native";

const MAP_URL = "https://www.openstreetmap.org/?mlat=10.72&mlon=122.56";

export default function App() {
  const [message, setMessage] = useState("");

  async function handoff(kind: "share" | "map") {
    try {
      if (kind === "map") await Linking.openURL(MAP_URL);
      else await Share.share({ message: "Meet at the library at 3 PM" });
      // Returning to the app does not prove a message was delivered
      setMessage("Returned to app");
    } catch (error) {
      setMessage(String(error));
    }
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <Button title="Share study meetup" onPress={() => handoff("share")} />
      <Button title="Open Iloilo map" onPress={() => handoff("map")} />
      <Text>{message}</Text>
    </View>
  );
}
