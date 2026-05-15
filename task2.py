# Largest of three numbers

a = 10
b = 20
c = 15

if a > b and a > c:
    print("Largest:", a)
elif b > c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Leap year

year = 2024

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")


# Vowel or consonant

ch = 'a'

if ch in ['a', 'e', 'i', 'o', 'u']:
    print(ch, "is a vowel")
else:
    print(ch, "is a consonant")


# Divisible by 5 and 11

num = 55

if num % 5 == 0 and num % 11 == 0:
    print(num, "is divisible by 5 and 11")
else:
    print(num, "is not divisible by 5 and 11")


# Sum of first N natural numbers

n = 5
sum = 0
i = 1

while i <= n:
    sum += i
    i += 1

print("Sum:", sum)


# Multiplication table

num = 5
i = 1

while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1


# Pyramid pattern

rows = 4

for i in range(rows):
    print(" " * (rows - i - 1) + "*" * (2 * i + 1))


# Number pattern

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()