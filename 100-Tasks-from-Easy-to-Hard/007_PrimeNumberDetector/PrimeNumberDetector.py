print()
print("Hi, this is a prime number detector!")
print("Привет, это определитель простых чисел!")

number = int(input("Enter a positive integer (2 - 2147483647): "))
# number = int(input("Введите положительное целое число от 2 до 2.147.483.647: "))

print()
print(f"The number is: {number}")
print()

if (number < 0):
    print("You have entered a negative number!")
    print("Negative numbers are not considered prime!")

if (number == 0):
    print("0 is not a prime or composite number!")

if (number == 1):
    print("1 is not a prime or composite number!")

if (number == 2):
    print("2 is a prime number!")

if (number == 3):
    print("3 is a prime number!")

if (number % 2 == 0):
    print(f"{number}/2={number/2}")
    print(f"{number} is not a prime number!")

# int number
i = 3
# int limit

"""
        limit = (int)Math.sqrt(number)
        // print("The number is:    " + number)

        while (i <= limit) {
            
            // print("The " + number + "/" + i + " is " + number/i)
            print("Checking divisor: " + i)
            
            if (number % i == 0) {
                print()
                print(number+"/"+i+"="+(number/i))
                print()
                print(number + " is not a prime number!")
                print()
                print("Limit is          " + limit)
                print("Limit^2 is:       " + (limit * limit))
                print("The number is:    " + number)
                // print("(Limit + 1)^2 is: " + ((limit + 1) * (limit + 1)))

                scanner.close()
                return
            }
            i = i + 2
        }

        print()
        print(number + " is a prime number!")
        print()
        print("Limit is          " + limit)
        print("Limit^2 is:       " + (limit * limit))
        print("The number is:    " + number)
        // print("(Limit + 1)^2 is: " + ((limit + 1) * (limit + 1)))
"""

print()
