import { Link } from "expo-router";
import { StyleSheet, Text, View } from "react-native";

export default function Home() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Agriconnect Home</Text>
      <Link href="/marketplace/products" style={styles.link}>
        Browse marketplace
      </Link>
      <Link href="/(app)/chats" style={styles.link}>
        Open chats
      </Link>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
    gap: 16,
    padding: 24,
  },
  title: {
    fontSize: 28,
    fontWeight: "700",
  },
  link: {
    color: "#1f7a3a",
    fontSize: 16,
    fontWeight: "600",
  },
});
