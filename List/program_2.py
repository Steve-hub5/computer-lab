#Program to accept countries and print the countries that have more than five letters in their name
l=[]
n = int(input("Enter the number of countries you want to input: "))
for i in range (n):
    _ = input("Enter the country: ")
    l.append(_)

for i in l:
    if len(i) > 5 :
        print(i)
