n = int(input())

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)


n = int(input())

tens = n // 10
ones = n % 10

m = tens + ones
j = tens * ones

if m + j == n:
    print("Great")
else:
    print("no")

initial_value = int(input())
daily_increase = int(input())
days = int(input())

total = 0
current_value = initial_value

for _ in range(days):
    total=total+ current_value
    current_value=current_value+daily_increase

print(total)


n = int(input())

if n == 0:
    print(0)
elif n == 1:
    print(1)
else:
    a=1
    b=1
    for _ in range(n):
        print(a, end=" ")
        c=a+b
        a=b
        b=c
