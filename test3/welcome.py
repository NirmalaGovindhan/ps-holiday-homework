a = int(input("Enter a:"))
b = int(input("Enter b:"))

for i in range(a + 1, b):
  if i % 2 != 0:
    print(i, end=" ")


n = int(input("Enter n: "))
a=1
b=1
c=0
for i in range(1,n+1):
  if a % 2 == 0:
    print(a, end=" ")
  c=a + b
  a=b
  b=c

n=int(input())
i = 1
while i <= 10:
  print(n * i)
  i =i+1

m = int(input("Enter month number: "))

if m == 3 or m == 4 or m == 5:
  print("Summer")
elif m == 6 or m == 7 or m == 8 or m == 9:
  print("Monsoon")
elif m == 10 or m == 11:
  print("Winter")
elif m == 12 or m == 1 or m == 2:
  print("Cool Season")
else:
  print("Invalid")


