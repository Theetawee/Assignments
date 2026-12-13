# Weekly borrowing statistics
borrowed_books = [23, 19, 31, 27, 22, 30, 25]

# Extracting records from week 2 to week 5 using slicing
weekly_records = borrowed_books[1:5]

# Replacing week 1 borrowing record with 20
borrowed_books[0] = 20

# Printing the results
print("Updated Borrowing Statistics:", borrowed_books)
print("Borrowing Records (Week 2 to Week 5):", weekly_records)
