import { Link } from "expo-router";
import { StyleSheet, Text, View } from "react-native";

export default function Payment() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Payment</Text>
      <Link href="/marketplace/cart" style={styles.link}>
        Back to cart
      </Link>
      <Link href="/(app)/home" style={styles.link}>
        Finish and go home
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
