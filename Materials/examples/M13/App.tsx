import { useState } from "react";
import { View, Text, Button } from "react-native";
import * as Notifications from "expo-notifications";

export default function App() {
  const [message, setMessage] = useState("");

  async function scheduleReminder() {
    try {
      // Android needs a channel; it sets the importance of the alert
      await Notifications.setNotificationChannelAsync("study", {
        name: "Study",
        importance: Notifications.AndroidImportance.DEFAULT,
      });
      const permission = await Notifications.requestPermissionsAsync();
      if (!permission.granted) {
        setMessage("Reminders disabled");
        return;
      }
      await Notifications.scheduleNotificationAsync({
        content: { title: "Study break", body: "Review one campus task." },
        trigger: {
          type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL,
          seconds: 10,
          channelId: "study",
        },
      });
      setMessage("Scheduled. Background the app to observe delivery.");
    } catch (error) {
      setMessage(String(error));
    }
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <Button title="Schedule local reminder" onPress={scheduleReminder} />
      <Text>{message}</Text>
    </View>
  );
}
