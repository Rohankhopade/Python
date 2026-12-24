def checkgreater(No1,No2):
    
    if (No1> No2):
        return True
    else:
        return False



def main():

    result = 0
    
    
    print("Please Enter the two numbers")

    No1= int(input("Enter the first Number: "))
    No2= int(input("Enter the Second Number: "))

    result = checkgreater(No1, No2)

    if (result== True):
        print("First Number is greater than second number")
    else:
        print("Second Number is greater than First number")


    


if __name__ == "__main__":
    main()