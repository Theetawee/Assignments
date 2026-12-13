# Create a tuple containing borrower details
borrower = ("John Doe", "B1023", "2025-10-15")

# Display the original tuple
print("Borrower Details:", borrower)

# Attempt to modify borrower details
try:
    borrower[0] = "James Smith"
except TypeError as error:
    print("Error:", error)

# Printing the length of the tuple
print("Number of data fields:", len(borrower))

# Printing each element using a loop
print("\nBorrower Information:")
for detail in borrower:
    print(detail)
