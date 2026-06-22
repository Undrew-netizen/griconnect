import { Stack } from "expo-router";

export default function MarketplaceLayout() {
  return (
    <Stack>
      <Stack.Screen name="products" options={{ title: "Products" }} />
      <Stack.Screen name="cart" options={{ title: "Cart" }} />
      <Stack.Screen name="payment" options={{ title: "Payment" }} />
    </Stack>
  );
}
