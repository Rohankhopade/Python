def add(A, B):
    
    Sum = A + B
    
    return Sum

def mul(A, B):

    mult = A * B

    return mult

def div(A,B):

    divide = A % B

    return divide

def sub(A,B):

    minus = A - B

    return minus




def main():

    A = int(input("Enter first Number: "))
    B = int(input("Enter Second Number: "))


    result1 = add(A,B)
    print("The addition of given two numbers is: ",result1)


    result2 = mul(A, B)
    print("The Multiplication of given two nummbers is: ",result2)


    result3 = div(A,B)
    print("The Division of the given two numbers is: ",result3)

    result4 = sub(A, B)
    print("The Multiplication of the given two numbers is: ",result4)











if __name__ == "__main__":
    main()