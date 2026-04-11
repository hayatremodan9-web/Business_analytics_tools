inventory = {
    'Lipstick': 50,
    'Mascara': 5,
    'Eyeliner': 12,
    'Foundation': 3
}

print("--- የክምችት ክትትል (Inventory Report) ---")
for item, quantity in inventory.items():
    if quantity < 10:
        print(f"⚠️ ማስጠንቀቂያ: {item} እያለቀ ነው! የቀረው: {quantity}")
    else:
        print(f"✅ {item}: በበቂ ሁኔታ አለ። ብዛት: {quantity}")
