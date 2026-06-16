try:
    num=int(input("Enter a number:"))
    result=10/num
    print("Result:",result)
except valueError:
    print("Error:invalid input! please enter a valid number.")
except divisionError:
    print("Error:Division by zero!")
