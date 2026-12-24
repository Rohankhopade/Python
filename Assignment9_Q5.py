def divisable(No1):
    if (No1 % 3 == 0 and No1 % 5 == 0):
        return True
    else:
        False

def main():
    
    result = 0
    print("Enter the number for divisibility check:")

    No1 = int(input("Enter the number: "))

    result = divisable(No1)

    if(result == True):
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")
    




if __name__ == "__main__":
    main()