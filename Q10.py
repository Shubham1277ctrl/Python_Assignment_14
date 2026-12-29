# Write a lambda function which accepts three numbers and returns the largest number.


class Starter:

    def Maximum(self, Num1, Num2, Num3):

        Result = lambda a, b, c: max(a, b, c)

        print("Largest number is:", Result(Num1, Num2, Num3))


def main():

    Num1 = int(input("Enter first number: "))
    Num2 = int(input("Enter second number: "))
    Num3 = int(input("Enter third number: "))

    obj = Starter()
    obj.Maximum(Num1, Num2, Num3)


if __name__ == "__main__":
    main()