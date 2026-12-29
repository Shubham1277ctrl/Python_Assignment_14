# Write a lambda function which accepts one number and returns square of that number.


# Square = lambda no:no**2
# no = Square(int(input("ENTER NUM OF YOUR CHOICE :")))
# print("THE SQUARE OF GIVEN NUM IS : ",no) 

def Square ():
    res = lambda no: no**2
    return res

def main():
    no = int(input("Enter Num of your choice :"))
    Result = Square()
    print("The Square of",no,"is :",Result(no))

if __name__ == "__main__":
    main()