# Q2. Write a lambda function which accepts one number and returns the cube of that number...

# Cube = lambda no : no*no*no
# no =Cube(int(input("Enter num of your choice :")))
# print("the cube of given num is :",no)


def Cube():
    Result = lambda no : no**3
    return Result
    
def main():
    no = int(input("Enter num of your choice :"))
    res =Cube()
    print("cube of given num is :",res(no))



if __name__ == "__main__":
    main()