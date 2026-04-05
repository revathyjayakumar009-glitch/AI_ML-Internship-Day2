#Print sum of first N numbers 
num = int(input("Enter a number: "))

i = 1
sum = 0

while i <= num:
    sum += i
    i += 1

print("Sum Of First N numbers:", sum)