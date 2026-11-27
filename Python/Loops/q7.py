products = [("Laptop", 150000, 3), ("Mouse", 2500, 0), ("Keyboard", 5000, 12), ("Monitor", 45000, 2)]
total = 0

for name, price, quantity in products:
  if quantity == 0:
   print(f"{name}: Quantity is 0")
  elif quantity < 4:
   print(f"{name}: Low stock")
  else:
   print(f"{name}: In stock")

total_items = price * quantity
total += total_items
print(f"Total: {total}")

