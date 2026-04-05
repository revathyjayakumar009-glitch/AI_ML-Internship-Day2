# Print even numbers 

num = int(input("Enter the Limit: "))
print("Even Numbers")

i = 1
while i <= num:
    if i % 2 == 0:
        print(i)
    i = i + 1
