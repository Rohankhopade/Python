def primeno(No):

    for i in range(1,No):
        if No % i == 0:
            return False

    return True




def main():

    No = int(input("Enter a number to check if it is prime number: "))

    

    result = primeno(No)

    if (result == True):
        print("The Given Number is prime number: ", No)
    else:
        print("The number is not an  prime number:", No)

    



if __name__ =="__main__":
    main()