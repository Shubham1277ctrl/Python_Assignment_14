# Write a lambda function which accepts one number and returns True if the number is odd otherwise False.

CheckOdd = lambda No :(No % 2 !=0)
No = int(input("enter num of your choice "))
result = CheckOdd(No)

if(result == True):
    print(True)
else:
    print(False)
                        
                       