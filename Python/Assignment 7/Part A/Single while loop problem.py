import math

# Q79
n = int(input("Enter a number: "))
i = 1
count = 0
while i<=n:
    if n%i==0:
        count += 1
    i+=1
if count == 2:
    print("Number is prime")
else:
    print("Number is not prime")


# Q80
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
if a > b:
    hcf = b
else:
    hcf = a
while True:
    if a%hcf==0 and b%hcf==0:
        break
    hcf-=1
print(hcf)
# Q81
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a>b:
    lcm = a
else:
    lcm = b
while True:
    if lcm %a == 0 and lcm %b == 0:
        break
    lcm+=1
print(lcm)

# Q82
n = int(input("Enter a number: "))
sum = 0
i =1
while i<n:
    if n%i==0:
        sum = sum+i
    i+=1
if sum == n:
    print("Number is perfect")
else:
    print("Number is not perfect")

# # Q83
# n = int(input("Enter a number: "))
# orignal = n
# sum = 0
# while n>0:
#     digit = n

# Q84
n = int(input("Enter a number: "))
orignal = n
digit= 0
arm = 0
len = int(math.log10(orignal))+1
while orignal>0:
    digit = orignal%10
    arm = arm+digit**len
    orignal = orignal//10
    
if (arm==n):
    print("Number is Armstrong")
else:
    print("Number is Not a Armstrong number")

# Q85
n = int(input("Enter a number: "))
binary = 0
place = 1

while n > 0:
    remainder = n % 2
    binary = binary + (remainder * place)
    place = place * 10
    n = n // 2  
print(binary)

# Q86
n = int(input("Enter a number: "))
i = 1
sum = 0
while i<n:
    if n%i==0:
        sum = sum+i
    i+=1

print(sum)

