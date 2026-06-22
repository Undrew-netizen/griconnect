import { Link } from "expo-router";
import { StyleSheet, Text, View } from "react-native";

export default function Cart() {
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Cart</Text>
      <Link href="/marketplace/payment" style={styles.link}>
        Continue to payment
      </Link>
      <Link href="/marketplace/products" style={styles.link}>
        Back to products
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
