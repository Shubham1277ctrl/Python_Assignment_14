# Write a lambda function which accepts two numbers and returns the maximum number.

# max = lambda n1,n2:n1>n2
# res = max(10,20)

# if(res == True):
#     print( "num1 is maximum then num2 ")
# else:
#     print("num1 is less than num2 ")



def starter():
    max = lambda no1, no2: no1 if no1 > no2 else no2
    return max


def main():

    no1 = int(input("Enter First Num: "))
    no2 = int(input("Enter Second Num: "))

    res = starter()
    ans = res(no1, no2)

    print("Maximum number is:", ans)


if __name__ == "__main__":
    main()







