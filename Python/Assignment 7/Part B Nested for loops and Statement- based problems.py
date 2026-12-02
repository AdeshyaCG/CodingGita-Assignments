# Q87
n = int(input("Enter a number: "))
i = 1
while i <= n:
    j = 1
    while j <= i:
        if j == i:
            print(j, end="")
        else:
            print(j, end=" ")
        j += 1
    print()
    i += 1


# Q88
r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))
i = 1
while i <= r:
    j = 1
    while j <= c:
        if i == 1 or i == r or j == 1 or j == c:
            print("*", end="")
        else:
            print(" ", end="")
        j += 1
    print()
    i += 1


# Q89
n = int(input("Enter a number: "))
i = 1
while i <= n:
    j = 1
    while j <= (n - i):
        print(" ", end="")
        j += 1
    k = 1
    while k <= i:
        print("*", end="")
        k += 1
    print()
    i += 1


# Q90
n = int(input("Enter a number: "))
i = 1
while i <= n:
    j = 1
    while j <= n:
        if j == n:
            print(i * j, end="")
        else:
            print(i * j, end=" ")
        j += 1
    print()
    i += 1


# Q91
n = int(input("Enter a number: "))
if n == 0:
    print(0)
else:
    a = 0
    b = 1
    print(a, end=" ")
    while b <= n:
        print(b, end=" ")
        next_term = a + b
        a = b
        b = next_term
    print()


# Q92
n = int(input("Enter a number: "))
num = 2
while num <= n:
    is_prime = True
    d = 2
    while d * d <= num:
        if num % d == 0:
            is_prime = False
            break
        d += 1
    if is_prime:
        print(num, end=" ")
    num += 1
print()


# Q93
n = int(input("Enter a number: "))
num = 0
while num <= n:
    if num == 0:
        print(0, end=" ")
    else:
        temp = num
        count = 0
        while temp > 0:
            count += 1
            temp = temp // 10

        temp = num
        total = 0
        while temp > 0:
            digit = temp % 10
            total += digit ** count
            temp = temp // 10

        if total == num:
            print(num, end=" ")
    num += 1
print()


# Q94
n = int(input("Enter a number: "))
num = 1
while num <= n:
    divisor_sum = 0
    d = 1
    while d < num:
        if num % d == 0:
            divisor_sum += d
        d += 1
    if divisor_sum == num:
        print(num, end=" ")
    num += 1
print()


# Q95
n = int(input("Enter a number: "))
a = 1
while a < (n - a):
    b = n - a
    print(f"{a} + {b}")
    a += 1


# Q96
s = int(input("Enter a number: "))
num = 10
while num <= 99:
    d1 = num // 10
    d2 = num % 10
    if d1 + d2 == s:
        print(num, end=" ")
    num += 1
print()


# Q97
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a < b:
    limit = a
else:
    limit = b

d = 1
while d <= limit:
    if a % d == 0 and b % d == 0:
        print(d, end=" ")
    d += 1
print()


# Q98
n = int(input("Enter a number: "))
found = False
a = 2
while a * a <= n:
    if n % a == 0:
        b = n // a

        a_is_prime = True
        d = 2
        while d * d <= a:
            if a % d == 0:
                a_is_prime = False
                break
            d += 1

        b_is_prime = True
        d = 2
        while d * d <= b:
            if b % d == 0:
                b_is_prime = False
                break
            d += 1

        if a_is_prime and b_is_prime:
            print(f"{a} * {b}")
            found = True
    a += 1

if not found:
    print("No prime factor pair")