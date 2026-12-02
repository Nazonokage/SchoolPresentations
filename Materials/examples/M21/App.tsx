import { useState } from "react";
import { View, Text, Button } from "react-native";

const steps = [
  "Clean launch",
  "Valid save and reload",
  "Invalid input rejected",
  "Failure and recovery",
  "Explain personal change",
];

export default function App() {
  const [completed, setCompleted] = useState<string[]>([]);

  function toggleStep(step: string) {
    setCompleted((current) =>
      current.includes(step) ? current.filter((item) => item !== step) : [...current, step],
    );
  }

  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      {steps.map((step) => (
        <Button
          key={step}
          title={(completed.includes(step) ? "✓ " : "○ ") + step}
          onPress={() => toggleStep(step)}
        />
      ))}
      <Text>
        Rehearsed {completed.length}/{steps.length}
      </Text>
    </View>
  );
}
