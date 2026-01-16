age = int(input("Enter your age:\n"))

# Determine ticket price
if age <= 5:
    ticket = 0
    print("Ticket fee is FREE.")
elif 6 <= age <= 12:
    ticket = 8
    print("Your ticket fee is RM 8.")
elif 13 <= age <= 17:
    ticket = 12
    print("Your ticket fee is RM 12.")
elif 18 <= age <= 59:
    ticket = 18
    print("Your ticket fee is RM 18.")
elif age >= 60:
    ticket = 10
    print("Your ticket fee is RM 10.")
else:
    print("Invalid age.")
    ticket = 0   # To avoid error

# Popcorn choice
popcorn = input("Would you like to buy popcorn? (yes/no)\n")

if popcorn.lower() == "yes":
    ticket += 5
    print("Popcorn added: RM 5")
elif popcorn.lower() == "no":
    print("No popcorn added.")
else:
    print("Invalid choice, no popcorn added.")

# Final output
print("Your total ticket price is: RM", ticket)
