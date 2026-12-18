import math

print("Welcome to the receipt generator")
customer = input("Enter the name of the customer: ")
itemPurchased = input(f"What item did {customer} purchase? ")
itemQuantity = int(input(f"What quantity of {itemPurchased} did {customer} purchase? "))
unitPrice = int(input(f"How much does a unit of {itemPurchased} costs? "))

amountPayable = itemQuantity * unitPrice

print(customer, " bought ", itemQuantity, " of ", itemPurchased, " at ₦",unitPrice, ". Therefore, ", customer, " is to pay a total of ₦",amountPayable)