Product = input("Product: ")
Price = float(input("Price: "))
Quantity = int(input("Quantity: "))
Discount_percent = float(input("Discount in %: "))
print(f"{Quantity} x {Product}")
total = Price * Quantity
print(f"Total   : {total:.2f} DH")
discount = total * Discount_percent / 100
print(f"Discount  : {discount:.2f} DH")
amount_to_pay = total - discount
print(f"Amount to pay : {amount_to_pay:.2f} DH")