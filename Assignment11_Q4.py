def digitcount(No):

    
    reverse = 0

    while No > 0:
        digit = No % 10
        reverse = reverse * 10 + digit
        No = No // 10

    return reverse





def main():
    Num = int(input("Enter the number to do reverse: "))

    result =digitcount(Num)

    print(result)







if __name__ == "__main__":
    main()