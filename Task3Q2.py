# Find largest of 3 numbers 
a=int(input("Enter first number:"))
b=int(input("Enter Second Number:"))
c=int(input("Enter Third Number"))

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)
