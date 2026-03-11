# This program multiplies two numbers entered by the user.
# The program also validates that the user enters only numeric values.

# Here we define two variables that are going to store the numbers entered by the user.
# At the beginning, the variables are set to None because they do not have a value yet.
numbers1 = None
numbers2 = None

# This while loop keeps running while the numbers are not equal to zero.
# The loop allows the program to continue asking for input until valid numbers are entered.
while numbers1 != 0 and numbers2 != 0:

    # The try block is used to test if the user input is valid.
    # The program is asking the user to enter two numbers for multiplication.
    try:
        numbers1 = int(input("\nPlease enter a number 1 for multiplication: "))
        numbers2 = int(input("\nPlease enter a number 2 for multiplication: "))  
        
        # If the numbers are entered correctly, the loop stops.
        break

    # If the user enters something that is not a number,
    # the program shows an error message and asks again.
    except:
        print("\nPlease enter only numbers")
      
# Here the program calculates the multiplication of the two numbers.
# The result is stored in the variable called multiplication.
multiplication = numbers1 * numbers2

# This line prints the result of the multiplication using an f-string.
print(f"\nthe multiplications numbers is {multiplication}")

# Finally, the program prints a message thanking the user for using the program.
print("\nthans for using the program")