n = int(input("Enter the number of integers you want to input: "))
l = []
for i in range(n):
  _ = int(input("Enter the number: "))
  l.append(_)

for i in l:
  if abs(i) % 10 == 8:
    print(i,end = " ")
              
