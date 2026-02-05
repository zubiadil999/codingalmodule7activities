# Double Check Number Program

print("🔢 Welcome to Double Check Number Program")

# Take input
num = int(input("Enter a number: "))

# Double the number
double_num = num * 2

print("Double of the number is:", double_num)

# Check even or odd
if double_num % 2 == 0:
    print("The doubled number is EVEN")
else:
    print("The doubled number is ODD")
