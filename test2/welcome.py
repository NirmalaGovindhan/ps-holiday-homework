n = int(input())

if n == 0:
    print(0)
elif n == 1:
    print(1)
else:
    a=0
    b=1
    c=0
    for i in range(n):
        print(b, end=" ")
        c=a+b
        a=b
        b=c
        
n=int(input())
a=0
b=1
if n==0 and n==1:
    print("0 1")
for i in range(1,n):
    c=a+b
    a=b
    b=c
print(a,b)

t = input()
k = int(input())

if t == 'P':
    rate = 30
elif t == 'L':
    rate = 20
elif t == 'O':
    rate = 15

amount = rate * k
tax = amount * 10 / 100
c = amount + tax

print(int(c))

balance = int(input())
withdraw_amount = int(input())

if withdraw_amount <= balance:
    remaining = balance - withdraw_amount
    print(remaining)
else:
    print("Insufficient Balance")