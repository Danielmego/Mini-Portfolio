print("Welcome to my Python program!")
sales = input("How many sales did you complete today? ")
sales = float(sales)
weekly_sales = sales * 7
print(f"You are on track to complete {weekly_sales} sales this week.")
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()