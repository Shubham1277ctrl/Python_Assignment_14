# Write a lambda function which accepts two numbers and returns the minimum number.

def starter():
    max = lambda no1, no2: no1 if no1 < no2 else no2
    return max


def main():

    no1 = int(input("Enter First Num: "))
    no2 = int(input("Enter Second Num: "))

    res = starter()
    ans = res(no1, no2)

    print("Minimum number is:", ans)


if __name__ == "__main__":
    main()