# Q6
def get_price(price, quantity):
    return price * quantity


bill_1 = get_price(50, 3)
bill_2 = get_price(20, 4)
print("Bill 1:", bill_1)
print("Bill 2:", bill_2)
print("Total:", bill_1 + bill_2)
# Ans
# Bill 1: 150
# Bill 2: 80
# Total: 130

# Q7
def add(a, b):
    return a + b

def double(number):
    return number * 2

answer = double(add(5, 3))
print(answer)
# Ans
# 16

# Q8
def rectangle(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter

a, p = rectangle(6, 4)
print("Area:", a)
print("Perimeter:", p)
# Ans
# Area: 24
# Perimeter: 20

# Q9
def get_discount(price):
    return price * 10 / 100

discount = get_discount(500)
final_price = 500 - discount

print("Discount:", discount)
print("Final price:", final_price)
print("Double discount:", discount * 2)
# Ans
# Discount: 50
# Final price: 450
# Double discount: 100

# Q10
def first_function(number):
    print(number * 2)

def second_function(number):
    return number * 2

result_1 = first_function(6)
result_2 = second_function(6)

print("First result:", result_1)
print("Second result:", result_2)
# Ans:
# First result: None
# Second result: 12

