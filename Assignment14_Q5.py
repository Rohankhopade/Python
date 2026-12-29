CheckEven = lambda A: (A % 2 == 0)

def main():
    No = int(input("Enter the number: "))
    A = CheckEven(No)
    print("Number is even : ", A)

if __name__ == "__main__":
    main()