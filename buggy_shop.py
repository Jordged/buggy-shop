# Ein kleiner Online-Shop: Warenkorb, Rabatte, Bestellübersicht

PRODUCTS = {
    "apfel":  {"price": 0.50, "stock": 10},
    "banane": {"price": 0.30, "stock": 5},
    "milch":  {"price": 1.20, "stock": 3},
    "brot":   {"price": 2.50, "stock": 0},
}

cart = []


def add_to_cart(product_name, quantity):
    product = PRODUCTS.get(product_name)

    if product is None:
        print(f"Produkt '{product_name}' existiert nicht.")
        return

    if product["stock"] == 0:
        print(f"'{product_name}' ist ausverkauft.")
        return

    if product["stock"] < quantity:
        print(f"Nicht genug '{product_name}' auf Lager. Verfügbar: {product['stock']}")
        return

    cart.append({
        "name": product_name,
        "quantity": quantity,
        "price": product["price"]
    })
    product["stock"] -= quantity
    print(f"{quantity}x {product_name} zum Warenkorb hinzugefügt.")


def calculate_total():
    total = 0
    for item in cart:
        total += item["price"] * item["quantity"]
    return total


def apply_discount(total, discount_percent):
    if discount_percent > 100 or discount_percent < 0:
        print("Ungültiger Rabatt.")
        return total

    discount = total * discount_percent / 100
    return total - discount


def print_receipt():
    if not cart:
        print("Der Warenkorb ist leer.")
        return

    print("\n===== QUITTUNG =====")
    for item in cart:
        line_total = item["price"] * item["quantity"]
        print(f"  {item['name']}: {item['quantity']}x {item['price']:.2f}€ = {line_total:.2f}€")

    total = calculate_total()
    final = apply_discount(total, 10)

    print(f"Zwischensumme: {total:.2f}€")
    print(f"Nach 10% Rabatt: {final:.2f}€")
    print("====================\n")


# --- Testlauf ---
add_to_cart("apfel", 3)
add_to_cart("banane", 2)
add_to_cart("brot", 1)
add_to_cart("kaffee", 1)

print_receipt()
