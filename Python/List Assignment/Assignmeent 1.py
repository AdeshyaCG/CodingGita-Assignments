# Q1
student_details = ["Aarav", 18, "B.TEch", 1]
print(student_details)
print(type(student_details))
print(len(student_details))

# Q2
languages = ["Python", "Java", "C", "C++", "JavaScript", "PHP"]
print("First element: ", languages[0])
print("Third element: ", languages[2])
print("Last element: ", languages[len(languages)-1])
print("Second-Last element: ", languages[len(languages)-2])
print("Element at index -4: ", languages[-4])

# Q3
cities = ["Delhi", "Mumbai", "Pune", "Jaipur", "Surat", "Kolkata"]
cities[1] = "Ahemdhabad"
cities[len(cities)-1] = "Chennai"
print("Updated cities", cities)

# Q4
numbers = [10, 20, 30, 40, 50, 60, 70, 80]
print(numbers[0:4])
print(numbers[2:6])
print(numbers[-1:-4:-1])
print(numbers[0:6:2])
print(numbers[::-1])

# Section 2

# Q5
numbers = [8, 12, 16, 20, 24]
for i in range(0, len(numbers),1):
    print("Index of", [i], numbers[i])
i = 0
while i<len(numbers):
    print("Index of", [i], numbers[i])
    i+=1

# Q6
marks = [78, 85, 92, 66, 89]
total_marks = 0
for i in range(0, len(marks), 1):
    total_marks+=marks[i]
print("Total marks: ", total_marks)
print("Average marks: ", total_marks/len(marks))

# Q7
digits = [1, 2, 3, 4, 5, 6]
i = len(digits)-1
while i>=0:
    print(digits[i],end="")
    i-=1
print()

# Q8
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
i = len(numbers)-1
while i>=0:
    if numbers[i]%2==0:
        print(numbers[i],end="")
    i-=1
    print(end="")
print()

# Q9
numbers = [10, -4, 0, 8, -2, 0, 5]
i = 0
positive = 0
negative=0
zero = 0
while i<=len(numbers)-1:
    if numbers[i]>0:
        positive+=1
    elif numbers[i]==0:
        zero+=1
    else:
        negative+=1
    i+=1
print("Positive numbers: ", positive)
print("Negative numbers: ", negative)
print("Zeros: ", zero)

# Section C

# Q10
numbers = [3, 8, 1, 6, 9, 4]

even_numbers = []
odd_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers = even_numbers + [num]
    else:
        odd_numbers = odd_numbers + [num]

print("Even:", even_numbers)
print("Odd:", odd_numbers)

# Q11
numbers = [14, 5, 29, -3, 18, 10]
largest = 0
smallest = 99999999
for num in numbers:
    if num>largest:
        largest = num
    if num<smallest:
        smallest = num
print("Largest: ", largest)
print("Smallest: ", smallest)

# Q12
first = [1, 2, 3, 2, 1]
second = [1, 2, 2, 3]

print("First list is a palindrome:", first == first[::-1])
print("Second list is a palindrome:", second == second[::-1])

# Q13
first = [10, 20, 30, 40]
second = [10, 20, 30, 40]
third = [10, 20, 40, 30]

print("first == second:", first == second)
print("first == third:", first == third)
print("second == third:", second == third)

# Q14
first = []
second = []
third = first

print("first == second:", first == second)
print("first is second:", first is second)
print("first == third:", first == third)
print("first is third:", first is third)

# 15``
numbers = [2, 4, 2, 5, 4, 6, 5, 7]
unique = []

for num in numbers:
    if num not in unique:
        unique = unique + [num]

print("Original list:", numbers)
print("List without duplicates:", unique)