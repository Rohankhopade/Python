def digitcount(No):

    
    Sum = 0

    while No > 0:
        digit = No % 10
        Sum = Sum + digit
        No = No // 10

    return Sum





def main():
    Num = int(input("Enter the number to do the sum of digits: "))

    result =digitcount(Num)

    print(result)







if __name__ == "__main__":
    main()