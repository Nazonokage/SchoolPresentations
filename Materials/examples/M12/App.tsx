import { useState } from "react";
import { View, Text, Button } from "react-native";

type CameraOutcome = "photo" | "cancelled" | "denied";
type CameraResult = { status: CameraOutcome; name?: string };

// Practice camera: it returns the outcome you choose, so no camera, permission
// dialog or extra package is needed. The branches below match the real camera.
async function practiceCamera(outcome: CameraOutcome): Promise<CameraResult> {
  if (outcome === "photo") return { status: "photo", name: "chair-photo-1.jpg" };
  return { status: outcome };
}

export default function App() {
  const [photoName, setPhotoName] = useState("");
  const [message, setMessage] = useState("");

  async function takePhoto(outcome: CameraOutcome) {
    try {
      const result = await practiceCamera(outcome);
      if (result.status === "denied") {
        setMessage("Camera denied. Continue without a photo.");
        return;
      }
      // "cancelled" is a normal choice: leave the screen as it was
      if (result.status === "photo" && result.name) {
        setPhotoName(result.name);
        setMessage("Photo attached.");
      }
    } catch (error) {
      setMessage(String(error));
    }
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      <Button title="Take photo (practice: allow)" onPress={() => takePhoto("photo")} />
      <Button title="Take photo (practice: cancel)" onPress={() => takePhoto("cancelled")} />
      <Button title="Take photo (practice: deny)" onPress={() => takePhoto("denied")} />
      {photoName !== "" && <Text>Attached: {photoName}</Text>}
      <Button title="Remove" onPress={() => setPhotoName("")} />
      <Text>{message}</Text>
    </View>
  );
}
