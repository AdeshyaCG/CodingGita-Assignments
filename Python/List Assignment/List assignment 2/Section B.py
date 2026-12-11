# Q26
word = input("Enter a word: ")
ch = input("Enter a character: ")

if ch in word:
    print(f"{ch} is present in {word}.")
else:
    print(f"{ch} is not present in {word}.")


# Q27
numbers = [12, 25, 38, 45, 50, 63]
num = int(input("Enter a number: "))

if num in numbers:
    print(f"{num} is present in the list.")
else:
    print(f"{num} is not present in the list.")


# Topic 2

# Q28
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")

full_name = first_name + " " + last_name
print("Full name:", full_name)


# Q29
first = [10, 20, 30]
second = [40, 50, 60]

combined = first + second
print("First list:", first)
print("Second list:", second)
print("Combined list:", combined)


# Topic 3

# Q30
n = int(input("How many numbers do you want to enter? "))
numbers = []

for i in range(1, n + 1):
    val = int(input(f"Enter {i}-number: "))
    numbers.append(val)

print("Final list:", numbers)
print("Total elements:", len(numbers))


# Q31
n = int(input("How many students? "))
students = []

for i in range(1, n + 1):
    name = input(f"Enter student {i} name: ")
    students.append(name)

print("Student names:", students)


# Q32
n = int(input("How many numbers? "))
original = []
evens = []

for i in range(1, n + 1):
    num = int(input(f"Enter number {i}: "))
    original.append(num)
    if num % 2 == 0:
        evens.append(num)

print("Original list:", original)
print("Even numbers:", evens)


# Topic 4

# Q33
first = [10, 20, 30]
second = first

second.append(40)
print("First list:", first)
print("Second list:", second)
print("Same object:", first is second)


# Q34
original = [2, 4, 6, 8]
copied = original.copy()

copied.append(10)
print("Original list:", original)
print("Copied list:", copied)
print("Same object:", id(original) == id(copied))


# Q35
original = [[1, 2], [3, 4]]
copied = original.copy()

copied[0].append(5)
copied[1] = [7, 8]

print("Original:", original)
print("Copied:", copied)


# Topic 5

# Q36
numbers = [10, 20, 40, 50]
num = int(input("Enter a number: "))
idx = int(input("Enter an index: "))

numbers.insert(idx, num)
print("Updated list:", numbers)


# Q37
names = ["Riya", "Aman", "Karan"]
new_name = input("Enter a name: ")

names.insert(0, new_name)
print("Updated names:", names)


# Topic 6

# Q38
morning_batch = ["Aarav", "Riya", "Kabir"]
evening_batch = ["Meera", "Dev"]

morning_batch.extend(evening_batch)
print("Morning batch:", morning_batch)
print("Evening batch:", evening_batch)


# Q39
numbers = []
numbers.extend([10, 20])
numbers.extend([30, 40, 50])

print("Final list:", numbers)
print("Length:", len(numbers))


# Topic 7

# Q40
numbers = [10, 20, 30, 40, 50]
removed = numbers.pop()

print("Updated list:", numbers)
print("Removed value:", removed)


# Q41
numbers = [5, 10, 15, 20, 25, 30]
idx = int(input("Enter index to remove: "))

removed = numbers.pop(idx)
print("Removed value:", removed)
print("Updated list:", numbers)


# Q42
numbers = [10, 20, 30, 20, 40, 20]
val = int(input("Enter value to remove: "))

numbers.remove(val)
print("Updated list:", numbers)


# Topic 8

# Q43
numbers = [10, 20, 30, 40, 50, 60, 70]
del numbers[1]
del numbers[2:4]

print("Final list:", numbers)


# Q44
subjects = ["Python", "Maths", "English", "Physics"]
subjects.clear()

print("Subjects:", subjects)
print("Length:", len(subjects))


# Topic 9

# Q45
numbers = [12, 25, 18, 25, 30, 25]
val = int(input("Enter number to search: "))

print("First occurrence index:", numbers.index(val))


# Q46
numbers = [2, 4, 2, 6, 2, 8, 4, 10]
val = int(input("Enter number: "))

print(f"{val} occurs {numbers.count(val)} times.")


# Topic 10

# Q47
numbers = [45, 12, 78, 23, 9, 56]

numbers.sort()
print("Ascending order:", numbers)

numbers.sort(reverse=True)
print("Descending order:", numbers)


# Q48
names = ["Rohan", "Aman", "Meera", "Karan", "Asha"]
names.sort()

print("Sorted names:", names)


# Q49
numbers = [10, 30, 20, 50, 40]
print("Before reverse:", numbers)

numbers.reverse()
print("After reverse:", numbers)


# Topic 11

# Q50
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("First element:", matrix[0][0])

matrix[0][0] = 10
print("\nUpdated matrix:", matrix)

print("\nMatrix elements:")
for row in matrix:
    for item in row:
        print(item)