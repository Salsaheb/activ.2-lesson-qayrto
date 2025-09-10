try:
    num1, num2 = eval(input("Enter two numbers, separated by a comma: "))
    result = num1 / num2
    print("Result is", result)

except ZeroDivisionError:
    print("Division by zero is an error !!")
except ValueError:
    print("Invalid input. Please enter numbers separated by a comma, like 1, 2")
except Exception:
    print("Wrong input")

else:
    # This runs only if no exception occurs
    print("Division successful!")

finally:
    # This always runs
    print("This will execute no matter what")