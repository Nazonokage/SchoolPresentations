import { useState } from "react";
import { View, Text, Button, Image } from "react-native";
import * as ImagePicker from "expo-image-picker";

export default function App() {
  const [uri, setUri] = useState("");
  const [message, setMessage] = useState("");

  async function takePhoto() {
    try {
      // Ask at the moment the student chooses the camera
      const permission = await ImagePicker.requestCameraPermissionsAsync();
      if (!permission.granted) {
        setMessage("Camera denied. Continue without a photo.");
        return;
      }
      const result = await ImagePicker.launchCameraAsync({ quality: 0.5 });
      if (!result.canceled) setUri(result.assets[0].uri);
    } catch (error) {
      setMessage(String(error));
    }
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <Button title="Take campus photo" onPress={takePhoto} />
      {uri !== "" && (
        <Image
          source={{ uri }}
          accessibilityLabel="Selected photo"
          style={{ width: 180, height: 180 }}
        />
      )}
      <Button title="Remove" onPress={() => setUri("")} />
      <Text>{message}</Text>
    </View>
  );
}
