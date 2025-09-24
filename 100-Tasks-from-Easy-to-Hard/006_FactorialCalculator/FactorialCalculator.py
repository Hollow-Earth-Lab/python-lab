print()
print("FactorialCalculator")
print()

number = int(input("Enter a positive integer from 0 to 20: "))

print()
print(f"The number is: {number}")
print()

if (number < 0):
    print("Factorial is undefined for negative numbers.")
    print()

if (number == 0):
    print("The factorial of 0 is: 1")
    print()

if (number > 20):
    print("Factorial too large for long type. Please enter a number <= 20.")
    print()

else:

    i = 1
    factorial = 1

    while i <= number:
        factorial = factorial * i
        print(f"{i}! = {factorial}")
        i = i + 1

print()
