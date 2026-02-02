# Lab 2 Exercises - Variables and Operators

# Asks the user for the item price and converts the input to a float
itemPrice = float(input("Enter the item price: "))

# this is the Fixed tax amount 
itemTax = 8.5

# Calculater for total price
totalPrice = itemPrice + itemTax

# Output
print("Tax on the item is", itemTax)
print("Total item price is", totalPrice)




# Lab 2 Exercises - Variables and Operators
# Author: Ayman Akhtar
# Description:
#   - Reads a single item price from the user (float)
#   - Calculates 20% tax on that price
#   - Shows total price for one item
#   - Asks how many items the user wants and calculates the final total

# Read the price of one item from the user and convert it to a float
itemPrice = float(input("Enter the item price: "))

# Calculate tax as 20% of the item price (i.e., itemPrice * 0.20)
# 20% = 20 / 100 = 0.20
itemTax = itemPrice * 0.20

# Calculate the total price for one item including tax
totalPrice = itemPrice + itemTax

# Display the tax and the total for one item
print("Tax on the item is", f"£{itemTax:.2f}")
print("Total item price is", f"£{totalPrice:.2f}")

# Ask the user how many items they want to buy (read as an integer)
numItems = int(input("How many items do you want to buy? "))

# Calculate the final cost for the specified number of items
finalCost = totalPrice * numItems

# Output a final message with proper formatting to 2 decimal places
print(f"The price for {numItems} items is £{finalCost:.2f}")





# Lab 2 Exercises - Variables and Operators 

def read_price():
    """Read a valid numeric price from the user."""
    while True:
        user_input = input("Enter the item price: ")
        try:
            price = float(user_input)
            if price < 0:
                print("Price cannot be negative. Please try again.")
                continue
            return price
        except ValueError:
            print("Please enter a valid number, e.g., 19.99")

def main():
    itemPrice = read_price()
    itemTax = 8.5  # fixed tax amount
    totalPrice = itemPrice + itemTax

    # output
    print(f"\nItem price: £{itemPrice:.2f}")
    print(f"Tax on the item is: £{itemTax:.2f}")
    print(f"Total item price is: £{totalPrice:.2f}")

if __name__ == "__main__":
    main()





    # Ask the user for their birth year
year = int(input("Enter the year you were born: "))

# --- Leap year check (simple rule used in the activity) ---
if year % 4 == 0:
    print("You were born in a leap year")
else:
    print("You were not born in a leap year")

# --- Compare with my birth year ---
MY_BIRTH_YEAR = 2002  # <-- Change this to YOUR actual birth year

if year == MY_BIRTH_YEAR:
    print("You were born in the same year as me!")
else:
    print("You weren't born in the same year as me")



    # Optional age comparison
if year < MY_BIRTH_YEAR:
    print("You're older than me")
elif year > MY_BIRTH_YEAR:
    print("You're younger than me")
else:
    print("You're the same age as me")






    # Ask the user for their birth year
year = int(input("Enter the year you were born: "))

# --- Leap year check (simple classroom rule: divisible by 4) ---
if year % 4 == 0:
    print("You were born in a leap year")
else:
    print("You were not born in a leap year")

# --- Compare with my birth year ---
MY_BIRTH_YEAR = 2002  # <-- Replace 2002 with YOUR actual birth year

if year == MY_BIRTH_YEAR:
    print("You were born in the same year as me!")
else:
    print("You weren't born in the same year as me")





    # Optional: say if the user is older, younger, or the same age
if year < MY_BIRTH_YEAR:
    print("You're older than me")
elif year > MY_BIRTH_YEAR:
    print("You're younger than me")
else:
    print("You're the same age as me")