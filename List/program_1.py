l=[]
n = int(input("Enter the number of numbers you want to input: "))
for i in range (n):
    _ = int(input("Enter the number: "))
    l.append(_)

l_3digits=[]
for i in l:
    if abs(i) > 99 :
        l_3digits.append(i)

print(l_3digits)
