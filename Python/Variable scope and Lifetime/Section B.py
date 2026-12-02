# Q19
def greet_student():
    student_name = "Rahul"
    print("Welcome to Python", student_name)
greet_student()
greet_student()

# Q20
a = int(input("Enter a number: "))
b = int(input("Enter second number: "))

def addition(a,b):
    print(a+b)
addition(a,b)

def subtraction(a,b):
    print(a-b)
subtraction(a,b)

def multiplication(a,b):
    print(a*b)
multiplication(a,b)

def devision(a,b):
    print(a/b)
devision(a,b)

#Q21
def display_result(name,marks):
    percent = (marks*100)/100
    print(f" Name: {name} Marks: {marks} Percentage: {percent} ")
display_result(name="Adeshya",marks="97")
display_result(name="Ashish",marks="95")
display_result(name="Saarthak",marks="90")

# Q22
visitor_count = 0
def record_visit():
    global visitor_count
    visitor_count +=1
    print("Updated visitor count")
for i in range(5):
    record_visit()
print("Total visitor: ", visitor_count)

# Q23
total_amount = 0
def add_item(price):
    global total_amount
    total_amount+=price
    print("Updated item: ", total_amount)
add_item(250)
add_item(250)
add_item(250)

# Q24
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius}C = {fahrenheit}F")
def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5 / 9
    print(f"{fahrenheit}F = {celsius}C")
celsius_to_fahrenheit(37)
fahrenheit_to_celsius(32)

# Q25
def find_largest(a,b,c):
    if a>b and a>c:
        largest = a
    elif b>a and b>c:
        largest = b
    else:
        largest = c
    print("Largest number: ", largest)
find_largest(2,4,5)
find_largest(3,6,23)

# Q26
def calculate_salary(name,salary):
    hra = (salary*20)/100
    ta = (salary*10)/100
    gross = salary+hra+ta
    print(f"Total gross salary of a {name}is: {gross}")
calculate_salary("Ankit", 60000)
calculate_salary("Rahul", 64000)
calculate_salary("Rahul", 54000)



