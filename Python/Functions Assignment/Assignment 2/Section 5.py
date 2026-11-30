# Q19
def order(item, quantity=1, price=100):
    return quantity * price

print(order("Pen"))
print(order("Notebook", 3))
print(order("Bag", 2, 500))
# Ans: 
# 100
# 300
# 1000

# Q20
def introduce(name, age, city):
    print(name, "is", age, "years old and lives in", city)

introduce("Rahul", city="Ahmedabad", age=19)
# Ans: 
# Rahul is 19 years old and lives in Ahmedabad
