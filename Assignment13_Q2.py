def Areaofcircle(R):
    pi = 3.14
    area = pi * R * R

    return area

    


def main():

    R=int(input("Enter the radius of circle: "))
   


    result= Areaofcircle(R)
    print("The area of given circle is : ",result)




if __name__ == "__main__":
    main()
