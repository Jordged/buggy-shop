# Multi-Kunden Shop — faire Lagerverwaltung mit Warteschlange
#
# Das Problem: 5 Kunden sehen alle "10 Äpfel auf Lager" und wollen je 3 kaufen.
# Ohne System würden alle 5 bestellen — aber es gibt nur 10 Stück (= max. 3 Kunden).
# Lösung: Warteschlange + sofortige Reservierung beim Einreihen.

PRODUCTS = {
    "apfel":  {"price": 0.50, "stock": 10},
    "banane": {"price": 0.30, "stock": 5},
    "milch":  {"price": 1.20, "stock": 3},
    "brot":   {"price": 2.50, "stock": 8},
}

# Reservierter Bestand — wird sofort beim Einreihen abgezogen
reserved = {name: 0 for name in PRODUCTS}

# Warteschlange: Kunden in der Reihenfolge ihres Eintreffens
queue = []

# Erledigte Bestellungen
completed_orders = []
failed_orders = []


def show_stock():
    print("\n--- Aktueller Lagerbestand ---")
    for name, data in PRODUCTS.items():
        available = data["stock"] - reserved[name]
        print(f"  {name}: {data['stock']} gesamt | {reserved[name]} reserviert | {available} verfügbar")
    print()


def join_queue(customer_name, shopping_list):
    """Kunde reiht sich ein und reserviert sofort seinen Bedarf."""
    print(f"[WARTESCHLANGE] {customer_name} möchte bestellen: {shopping_list}")

    # Prüfen ob genug verfügbar ist (verfügbar = lager - bereits reserviert)
    for product, qty in shopping_list.items():
        if product not in PRODUCTS:
            print(f"  ✗ '{product}' existiert nicht — {customer_name} kann nicht bestellen.")
            failed_orders.append({"customer": customer_name, "reason": f"Produkt '{product}' unbekannt"})
            return

        available = PRODUCTS[product]["stock"] - reserved[product]
        if qty > available:
            print(f"  ✗ Nur noch {available}x '{product}' verfügbar — {customer_name} bekommt nichts.")
            failed_orders.append({"customer": customer_name, "reason": f"Nicht genug '{product}' (wollte {qty}, verfügbar {available})"})
            return

    # Alles verfügbar → sofort reservieren
    for product, qty in shopping_list.items():
        reserved[product] += qty

    queue.append({"customer": customer_name, "items": shopping_list})
    print(f"  ✓ {customer_name} ist in der Warteschlange. Platz #{len(queue)}")


def process_queue():
    """Alle Bestellungen in der Warteschlange abarbeiten."""
    print("\n===== BESTELLUNGEN WERDEN VERARBEITET =====")

    for order in queue:
        customer = order["customer"]
        items = order["items"]
        total = 0

        print(f"\n  Bestellung von {customer}:")
        for product, qty in items.items():
            price = PRODUCTS[product]["price"]
            line = price * qty
            total += line

            # Lager tatsächlich reduzieren + Reservierung aufheben
            PRODUCTS[product]["stock"] -= qty
            reserved[product] -= qty

            print(f"    {qty}x {product} à {price:.2f}€ = {line:.2f}€")

        discount = total * 10 / 100
        final = total - discount
        print(f"  Zwischensumme: {total:.2f}€ | -10% Rabatt: {final:.2f}€")
        completed_orders.append({"customer": customer, "total": final})

    print("\n===========================================")


def show_summary():
    print("\n===== ZUSAMMENFASSUNG =====")
    print(f"Erfolgreiche Bestellungen: {len(completed_orders)}")
    for o in completed_orders:
        print(f"  ✓ {o['customer']}: {o['total']:.2f}€")

    if failed_orders:
        print(f"\nAbgelehnte Bestellungen: {len(failed_orders)}")
        for o in failed_orders:
            print(f"  ✗ {o['customer']}: {o['reason']}")
    print("===========================\n")


# --- Simulation: 5 Kunden kommen gleichzeitig an ---
print("===== KUNDEN REIHEN SICH EIN =====\n")

show_stock()

join_queue("Anna",  {"apfel": 3, "milch": 1})
join_queue("Ben",   {"apfel": 3, "banane": 2})
join_queue("Clara", {"apfel": 3, "milch": 2})   # Milch knapp!
join_queue("David", {"banane": 5, "brot": 2})
join_queue("Eva",   {"apfel": 3, "banane": 2})   # Äpfel könnten knapp werden

show_stock()

process_queue()
show_summary()
show_stock()
