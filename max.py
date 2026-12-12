daily_orders = [
    120,
    150,
    180,
    90,
    200,
]  # each number represnts cups of coffee sold per day
PRICE_PER_CUP = 5

daily_revenue = list(map(lambda cups: cups * PRICE_PER_CUP, daily_orders))
highest_sales = max(daily_orders)
highest_revenue = max(daily_revenue)

print("Daily revenues:", daily_revenue)
print("Highest cups sold in one day:", highest_sales)
print("Highest daily sales value: $", highest_revenue)
