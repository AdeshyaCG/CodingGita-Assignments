# Q11
def greet(name, message="Welcome"):
    print(message, name)

greet("Rohan")
greet("Meera", "Good Morning")
# Ans:
# Welcome Rohan
# Good Morning Meera

# Q12
def calculate_bill(units, rate=5):
    return units * rate

print(calculate_bill(10))
print(calculate_bill(10, 8))
print(calculate_bill(5))
# Ans: 
# 50
# 80
# 25

# Q13
def calculate_salary(basic, bonus=1000, deduction=500):
    return basic + bonus - deduction

print(calculate_salary(20000))
print(calculate_salary(20000, 3000))
print(calculate_salary(20000, 3000, 1000))
# Ans: 
# 20500
# 22500
# 22000

# Q14
def calculate_total(price, quantity=2):
    total = price * quantity
    return total

amount = calculate_total(150)
print(amount)

amount = calculate_total(150, 4)
print(amount)
# Ans:
# 300
# 600

# Q15
def make_message(name, course="Python", institute="ABC College"):
    return name + " is learning " + course + " at " + institute

print(make_message("Asha"))
print(make_message("Kabir", "Java"))
print(make_message("Neha", "C++", "XYZ Institute"))
# Ans: 
# Asha is learning Python at ABC Collage
# Kabir is learning Java  at ABC Collage
# Neha is learning C++ at XYZ Institute
