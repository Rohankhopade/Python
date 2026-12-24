
def digitcount(No):

    count = 0

    while No > 0:
        digit = No % 10
        count = count + 1
        No = No // 10

    return count





def main():
    Num = int(input("Enter the number to count digits: "))

    result =digitcount(Num)

    print(result)







if __name__ == "__main__":
    main()