import { View, Text, Button } from "react-native";
import { useAudioPlayer, useAudioPlayerStatus } from "expo-audio";

export default function App() {
  const player = useAudioPlayer(require("./tone.wav"));
  const status = useAudioPlayerStatus(player);

  async function playCue() {
    await player.seekTo(0); // rewind first, otherwise Play would resume after Pause
    player.play();
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      {/* The label follows the player status, so it still helps when muted */}
      <Text>Study timer sound • {status.playing ? "playing" : "idle"}</Text>
      <Button title="Play cue" onPress={playCue} />
      <Button title="Pause" onPress={() => player.pause()} />
    </View>
  );
}
