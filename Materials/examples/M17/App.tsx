import { View, Text } from "react-native";

// The rule as a sentence: a title is valid if, after trimming, it has 1 to 80 characters.
function isValidTitle(text: string) {
  const trimmed = text.trim();
  return trimmed.length > 0 && trimmed.length <= 80;
}

type TestCase = { name: string; input: string; expected: boolean };

const testCases: TestCase[] = [
  { name: "whitespace only", input: " ", expected: false },
  { name: "normal title", input: "Book", expected: true },
  { name: "81 characters", input: "x".repeat(81), expected: false },
];

export default function App() {
  return (
    <View style={{ flex: 1, padding: 24, paddingTop: 60, gap: 12 }}>
      {testCases.map((testCase, index) => (
        <Text key={testCase.name}>
          Case {index + 1} ({testCase.name}):{" "}
          {isValidTitle(testCase.input) === testCase.expected ? "PASS" : "FAIL"}
        </Text>
      ))}
    </View>
  );
}
