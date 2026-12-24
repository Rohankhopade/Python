def binary(No):
    result = ""

    while No != 0:
        digit = No % 2
        result = str(digit) + result
        No= No // 2

    return result



def main():

    No =int(input("Enter the number: "))

    result1 = binary(No)

    print(result1)






if __name__ == "__main__":
    main()