# Q5. Write a lambda function which accepts one number and returns True if the number is even otherwise False



CheckEven = lambda No : (No % 2 == 0)

No = int(input("enter num "))

Result = CheckEven(No)

if(Result == True):
    print("It is Even number")
else:
    print("It is Odd number")