# Q16
def student(name, age, course):
    print(name)
    print(age)
    print(course)

student(age=18, course="B.Tech", name="Arjun")
# Ans: 
# Arjun
# 18
# B.Tech

# Q17
def calculate(a, b, c):
    return a + b * c

print(calculate(c=4, a=2, b=3))
print(calculate(b=5, c=2, a=10))
# Ans: 
# 16
# 20

# Q18
def calculate_amount(price, quantity, discount):
    total = price * quantity
    return total - discount

amount = calculate_amount(discount=50, quantity=3, price=200)
print("Payable amount:", amount)

# Ans: 
# Payable amount: 550