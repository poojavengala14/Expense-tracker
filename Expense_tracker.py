
# Expense Tracker Program

total = 0

n = int(input("How many expenses do you want to enter? "))

for i in range(1, n + 1):
    expense = float(input(f"Enter expense {i}: "))
    total += expense

print("\n----- Expense Summary -----")
print("Number of Expenses :", n)
print("Total Spent        :", total)

average = total / n
print("Average Expense    :", round(average, 2))
