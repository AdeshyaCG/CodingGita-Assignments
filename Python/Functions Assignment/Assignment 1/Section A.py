# Q1
def display_welcome():
    print("Welcome to Python Programming" \
    "Lets learn Functions")
display_welcome()

# Q2
def display_student_card(name,age,course):
    print("+----------------------+")
    print("|    Student Card      |")
    print("+----------------------+")
    print("|  Name   : ", name + "     |")
    print("|  Age    : ", age ,  "       |")
    print("|  Course : ", course,"   |")
    print("+----------------------+")
    print()

display_student_card("Adeshya", 18,"BTech")
display_student_card("Priya", 19,"BCA")
display_student_card("Aman", 20,"B.Sc")

# Q3
number = int(input("Enter a number: "))
def calculate_square(number):
    square = number**2
    print(square)
calculate_square(number)
def calculate_cube(number):
    cube = cube**3
    print(cube)
calculate_cube(number)
def calculate_double(number):
    double = number*2
    print(double)
calculate_double(number)

# Q4
def calculate_simple_intrest(principal,rate,time):
    si =  (principal*rate*time)/100
    print(si)
    total = principal+si
    print(total)
calculate_simple_intrest(5000,5,2)

# Q5
def check_even_odd(number):
    if number%2==0:
        print(f"{number} is an even number")
    else:
        print(f"{number} is an odd number")
check_even_odd(12)

