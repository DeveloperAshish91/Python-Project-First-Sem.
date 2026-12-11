# Available Item In shop___________________________________________________________________________________________________________________________________________
inventory = {
    1: ["Rice", "50/kg", "100 kg"],
    2: ["Sugar", "45/kg", "50 kg"],
    3: ["Milk", "30/l", "40 l"],
    4: ["Oil", "150/l", "20 l"],
}

# Add to Cart In Empty List_______________________________________________________________________________________________________________________________________
cart = []

while True:
    print("\n--- INVENTORY ---")
    for num, info in inventory.items():
        print(f"{num}. {info[0]} - Rs.{info[1]} (Stock: {info[2]})")
    print("0. Finish & Print Bill")

    choice = int(input("\nEnter item number (0-4): "))

    if choice == 0:
        break

    if choice in inventory:
        item_name = inventory[choice][0]
        
        # Shorting the Stock and Price_____________________________________________________________________________________
        price = float(inventory[choice][1].split("/")[0])
        stock_parts = inventory[choice][2].split(" ")
        stock = float(stock_parts[0])
        unit = stock_parts[1]

        # Out of Stock__________________________________________________________________________________________________________
        if stock == 0:
            print(f"Sorry! {item_name} is Out of Stock!")
            continue

        qty = float(input(f"Enter quantity for {item_name} ({unit}): "))

        if qty <= 0:
            print("Invalid quantity! Please enter more than 0.")

        # CASE 1: Quantity is in Stock______________________________________________________________________________________
        elif qty <= stock:
            total = price * qty
            new_stock = stock - qty
            inventory[choice][2] = f"{new_stock} {unit}"  # Stock update
            cart.append(f"{item_name} x {qty}{unit} = Rs.{total}")
            print("Added to cart!")

        # CASE 2: If the customer requests a quantity greater than the available stock____________________________________________
        else:
            print(f"Only {stock} {unit} {item_name} available in stock!")
            add_all = input(f"Do you want to add all remaining {stock} {unit}? (y/n): ").lower()
            
            if add_all == 'y':
                total = price * stock
                inventory[choice][2] = f"0 {unit}"  
                cart.append(f"{item_name} x {stock}{unit} = Rs.{total}")
                print(f"Added all {stock} {unit} {item_name} to cart!")
            else:
                print("Item not added. Please enter a smaller quantity next time.")
    else:
        print("Invalid choice! Please enter 0 to 4.")

# Bill Calculation________________________________________________________________________________________________________________________________________________
subtotal = 0
for line in cart:
    amount = float(line.split("Rs.")[1])
    subtotal += amount

discount = subtotal * 0.10 if subtotal >= 1000 else 0
after_discount = subtotal - discount
gst = after_discount * 0.05
final_bill = after_discount + gst

# Read The Bill __________________________________________________________________________________________________________________________________________________
bill = "\n--- GROCERY BILL ---\n"
for line in cart:
    bill += line + "\n"

bill += f"Subtotal: Rs.{subtotal}\n"
bill += f"Discount (10%): Rs.{discount}\n"
bill += f"GST (5%): Rs.{gst}\n"
bill += f"Final Bill: Rs.{final_bill}\n"
bill += "--------------------\n"

# Save The Bill___________________________________________________________________________________________________________________________________________________
print(bill)

with open("bills.txt", "a") as file:
    file.write(bill)

print("Bill saved to bills.txt!")
