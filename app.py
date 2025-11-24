print("Welcome to my Python program!") #Welcome message
sales = input("How many sales did you complete today? ") # This willl be where the user imputs their sales
sales = float(sales)
weekly_sales = sales * 7 #Calculation made for sales estimate for the week
print(f"You are on track to complete {weekly_sales} sales this week.")
try:
    sales = float(sales)
except ValueError:
    print("Please enter a valid number.") #Message that will show if user inputs something that is not a number
    exit()