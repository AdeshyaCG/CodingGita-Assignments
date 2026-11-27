# Q11
def greet_user(name, message="Welcome to Python!"):
    print(f"Hello {name}!")
    print(message)
    print()

greet_user("Rahul", "Good Morning!")
greet_user("Priya")
greet_user("Aman", message="Keep Learning!")
greet_user("Adeshya", "Happy Coding!")

# Q12
def calculate_electricity_bill(units, rate=7):
    bill = units*rate
    return bill

bill_1 = calculate_electricity_bill(100)
bill_2 = calculate_electricity_bill(100, 8)
bill_3 = calculate_electricity_bill(rate=6, units=100)

print(f"Bill 1: {bill_1}")
print(f"Bill 2: {bill_2}")
print(f"Bill 3: {bill_3}")

# Q13
def calculate_salary(basic_salary, bonus=2000, deduction=500):
    salary = basic_salary+bonus-deduction
    return salary

print(calculate_salary(25000))
print(calculate_salary(25000, 3000))
print(calculate_salary(25000, 3000, 1000))
print(calculate_salary(basic_salary=25000, deduction=800, bonus=4000))