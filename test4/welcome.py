N = int(input())
K = int(input())

a=1
b=1
for i in range(1, N + 1):
    if i > K:
        print(a, end=" ")
    c=a+b
    a=b
    b=c



n = int(input())

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)

units= int(input())
if units <= 100:
    bill = units * 8
elif units <= 300:
    bill = (100 * 8) + ((units - 100) * 12)
else:
    bill = (100 * 8) + (200 * 12) + ((units - 300) * 15)
print(bill)


a = int(input())
b = int(input())

for i in range(b, a - 1, -1):
    print(i, end=" ")