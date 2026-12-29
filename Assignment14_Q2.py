Cube = lambda A: (A * A * A )

def main():
    No = int(input("Enter the number: "))
    A = Cube(No)
    print("Cube is =", A)

if __name__ == "__main__":
    main()