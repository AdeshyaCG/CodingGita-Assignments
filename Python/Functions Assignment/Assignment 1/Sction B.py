# Q6
def find_largest(number_1,number_2):
    if number_1>number_2:
        print(f"{number_1} is greater than {number_2}")
    else:
        print(f"{number_2} is greater than {number_1}")
find_largest(25,40)

# Q7
def celsius_to_fahrenheit(celsius):
    f = (celsius*9/5)+32
    print(f)
celsius_to_fahrenheit(0)
def fahrenheit_to_celsius(fahrenheit):
    c = (fahrenheit*5/9)-32
    print(c)
fahrenheit_to_celsius(25)

# Q8


# Q9
def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
    total = mark_1+mark_2+mark_3+mark_4+mark_5
    percent = total/5
    print(total)
    print(f"{percent}%")
calculate_result(75, 80, 65, 90, 70)

# 10
def rectangle_details(length,breadth):
    area = length*breadth
    perimeter = 2*(length+breadth)
    print(f"Area: {area}")
    print(f"Perimeter: {perimeter}")
rectangle_details(10,5)