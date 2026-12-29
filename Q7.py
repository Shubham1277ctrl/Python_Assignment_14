# Write a lambda function which accepts one number and returns True if divisible by 5

Div = lambda No :(No % 5==0)

No = int(input("Enter num of your choice :"))
result = Div(No)

if(result==True):
    print(True)
else:
    print(False)