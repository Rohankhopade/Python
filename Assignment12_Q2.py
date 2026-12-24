
def factors(No):

    for i in range (1,No+1):
        if (No % i == 0):
            print(i, end = " ")




def main():

    No = int(input("Enter the number: "))


    result = factors(No)





if __name__ == "__main__":
    main()