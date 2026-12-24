def cube(No1):
    return No1 * No1 * No1


def main():
    
    result = 0

    print("Enter the Number you want to cube: ")

    No1 = int(input("Enter the Number: "))

    result =cube(No1)

    print(result)




if __name__ == "__main__":
    main()