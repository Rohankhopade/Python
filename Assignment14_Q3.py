Maximum = lambda A, B: (A if A > B else B)

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    A = Maximum(No1, No2)
    print("Maximum Number is =", A)

if __name__ == "__main__":
    main()