n = int(input("Please enter how many number you want to enter: "))
l=[]
for i in range(n):
  _=int(input("Enter the number: "))
  l.append(_)
l_even=[]
for i in range(0,len(l)):
  if i%2==0:
    l_even.append(l[i]*3)
  else:
    l_even.append(l[i])
print("New list: ",l_even)
