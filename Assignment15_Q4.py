from functools import reduce

Addition = lambda A,B : (A + B)

def main():
    Data = []
    Size = int(input("Enter number of elements : "))

    

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Entered Data :",Data)

    RData = reduce(Addition,Data)

    print("Addition Of All Elements is : ",RData)


if __name__ == "__main__":
    main()