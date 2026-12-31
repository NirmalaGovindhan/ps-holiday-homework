n = int(input())

if n == 0:
    print(0)
else:
    a=0
    b=1
    for _ in range(n - 1):
        c=a+b
        a=b
        b=c

    for _ in range(n):
        print(a, end=" ")
        c=a+b
        a=b
        b=c


a = int(input())
b = int(input())
c = int(input())

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)


ch = input()

if ch in ('a', 'e', 'i', 'o', 'u'):
    print("Vowel")
else:
    print("Consonant")



n = int(input())

if n == 0:
    product = 0
else:
    product = 1
    while n > 0:
        digit = n % 10
        product *= digit
        n //= 10

print(product)