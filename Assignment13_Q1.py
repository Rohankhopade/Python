
def AreaofRectangle(A, B):
    area = A * B

    return area

    




def main():

    A=int(input("Enter the length of rectangle: "))
    B=int(input("Enter the Width of rectangle: "))


    result= AreaofRectangle(A, B)
    print("The area of given rectangle is : ",result)




if __name__ == "__main__":
    main()
