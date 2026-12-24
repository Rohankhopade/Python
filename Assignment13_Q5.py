

def main():

    marks = int(input("Enter the marks : "))

    if (marks >= 75):
        print("You have passed with distinction!")
    elif (marks >= 60 and marks <= 74):
        print("You have passed with First Class!")
    elif (marks >=50 and marks <=60):
        print("You have passed with Second Class!")
    else:
        print("You are fail !!")

    







if __name__ == "__main__":
    main()