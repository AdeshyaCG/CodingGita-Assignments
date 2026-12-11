# Q1
text = "python"

print("p" in text)
print("P" in text)
print("tho" in text)
print("java" in text)
# True
# False
# True
# False

# Q2
numbers = [10, 20, 30, 40, 50]

print(10 in numbers)
print(25 in numbers)
print(50 in numbers)
print(10 not in numbers)
# True
# False
# True
# False

# Topic 2

# Q3
a = "Good"
b = "Morning"
print(a + b)
print(a + " " + b)
# GoodMorning
# Good Morning

# Q4
first = [1, 2]
second = [3, 4]
result = first + second
print(result)
print(first)
print(second)
# [1,2,3,4]
# [1,2]
# [3,4]

# Q5
numbers = []
numbers.append(10)
numbers.append(20)
numbers.append(30)
print(numbers)
print(len(numbers))
# [10,20,30]
# 3

# Q6
details = []
details.append("Aarav")
details.append(18)
details.append(True)
details.append(75.5)
print(details)
print(type(details[1]))
print(type(details[2]))
# ["Aarav", 18, True, 75.5]
# int
# bool

# Topic 4

# Q7
a = 10
b = a
b += 1
print(a)
print(b)
# 10
# 11

# Q8
first = [1, 2, 3]
second = first
second += [4]
print(first)
print(second)
print(first is second)
# [1,2,3,4]
# [1,2,3,4]
# True

# Q9
first = [5, 10, 15]
second = first
second.append(20)
print(first)
print(second)
print(id(first) == id(second))
# [5,10,15,20]
# [5,10,15,20]
# True

# 10
first = [1, 2, 3]
second = first.copy()
second.append(4)
print(first)
print(second)
print(first is second)
print(first == second)
# [1,2,3]
# [1,2,3,4]
# False
# False

# Q11
first = ["red", "green", "blue"]
second = first.copy()
print(first == second)
print(first is second)
print(id(first) == id(second))
# True
# False
# False

# Topic 5:

# Q12
numbers = [10, 30, 40]
numbers.insert(1, 20)
numbers.insert(0, 5)
print(numbers)
# [5,10,20,30,40]

# Q13
numbers = [0, 1]
numbers.insert(5, 2)
print(numbers)
print(numbers[2])
# [0,1,2]
# 2

# Topic 6:

# Q14
first = [1, 2]
second = [3, 4]
first.extend(second)
print(first)
print(second)
#[1,2,3,4]
# [3,4]

# Q15
numbers = []
numbers.extend([1, 2])
numbers.extend([[3, 4]])
print(numbers)
print(len(numbers))
print(numbers[2])
# [1,2,[3,4]]
# 3
# [3,4]

# Topic 7

# Q!6
numbers = [10, 20, 30, 40]
removed = numbers.pop()
print(numbers)
print(removed)
# [10,20,30]
# 40

# Q17
numbers = [10, 20, 30, 40, 50]
removed = numbers.pop(1)
print(numbers)
print(removed)
# [10, 30, 40, 50]
# 20

# Q18
numbers = [1, 2, 2, 3, 2, 4]
numbers.remove(2)
print(numbers)
print(numbers.count(2))
# [1, 2, 3, 2, 4]
# 2

# Topic 8

# Q19
numbers = [10, 20, 30, 40, 50]
del numbers[1]
print(numbers)
# [10, 30, 40, 50]

# Q20
numbers = [10, 20, 30, 40, 50, 60]
del numbers[1:4]
print(numbers)
# [10,,50,60]

# Q21
numbers = [1, 2, 3, 4]
numbers.clear()
print(numbers)
print(len(numbers))
# []
# 0


# Topic 9:

# Q22
numbers = [10, 20, 30, 20, 40]
print(numbers.index(20))
print(numbers.index(40))
# 1
# 4

# Q23
numbers = [1, 2, 3, 3, 3, 4, 4, 5]
print(numbers.count(3))
print(numbers.count(4))
print(numbers.count(7))
# 3
# 2
# 0

# Topic 10 

# Q24
numbers = [20, 10, 5, 10, 13, 34]
numbers.sort()
print(numbers)
words = ["ball", "apple", "cat"]
words.sort()
print(words)
# [5, 10, 10, 13, 20, 34]
# ['apple', 'ball', 'cat']

# Q25
first = [5, 2, 8, 1]
first.sort()
print(first)
first.reverse()
print(first)
second = [5, 2, 8, 1]
second.reverse()
print(second)
# [1, 2, 5, 8]
# [8, 5, 2, 1]
# [1, 8, 2, 5]

