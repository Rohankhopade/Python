def perfectNo(No):
    fact = 1
    Sum= 0

    for i in range(1,No):
        if (No % i ==0):
            Sum = Sum + i

    return Sum





def main():

    No =int(input("Enter a Number: "))

    result = perfectNo(No)

    if (result == No):
        print("The given number is perfect number: ",No)
    else:
        print("The given number is not an perfect number: ",No)






if __name__ == "__main__":
    main()