# Q1
def show_number():
    number = 5
    number = number + 1
    print(number)

show_number()
show_number()
# Ans:
# 6
# 7

# Q2
number = 100

def show_number():
    number = 50
    print("Inside:", number)

show_number()
print("Outside:", number)
# Ans:
# Inside: 50
# Outside: 100

# Q3
college = "ABC College"

def display():
    print("Welcome to", college)

display()
print(college)
# Ans: 
# Welcome to ABC Collage
# ABC Collage

# Q4
# Because there is nothing assigned to 

# Q5
x = 10

def demo():
    print(x)
    local_x = 20
    print(local_x)

demo()
print(x)
# Ans:
# 10
# 20
# 10

# Q6
score = 15

def update_score():
    global score
    score = score + 5
    print("Inside:", score)

update_score()
print("Outside:", score)
# Ans:
# Inside 20
# Outside 20

# Q7
def first():
    value = 10
    print(value)

def second():
    value = 25
    print(value)

first()
second()
first()
# Ans:
10
25
10

# Q8
if True:
    message = "Python is easy"

print(message)
# Ans:
# Python is easy

# Q9
for number in range(4):
    pass

print(number)
# Ans:
# 3

# Q10
number = 100

for number in range(2, 5):
    pass

print(number)
# Ans:
# 4

# Q11
for count in range(0):
    pass

print(count)
# Ans:
# Error count is not defined

# Q12
count = 1

while count <= 4:
    last_value = count * 2
    count += 1

print(last_value)
# Ans:
# 8

# Q13
count = 5

while count < 5:
    result = count * 10

print(result)
# Ans:
# "name result is not defined"
# bedause of condition is not defined 5<5 is not possible

# Q14
def calculate():
    for number in range(3):
        pass

    print(number)

calculate()
# Ans:
# 2

# Q15
def calculate():
    result = 25
    print(result)

calculate()
print(result)
# Ans:
# 25
# error result is not defined

# Q16
def outer():
    number = 40

    def inner():
        print(number)

    inner()

outer()
# Ans:
# 40

# Q17
value = 100

def outer():
    value = 50

    def inner():
        value = 20
        print("Inner:", value)

    inner()
    print("Outer:", value)

outer()
print("Global:", value)
# Ans:
# Inner: 20
# Outer: 50
# Global: 100

# Q18
def outer():
    count = 5

    def inner():
        nonlocal count
        count = count + 3
        print("Inner:", count)

    inner()
    print("Outer:", count)

outer()
# Ans: 
# Inner: 8
# Outer: 8