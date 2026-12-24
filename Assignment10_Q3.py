def main():
    fact = 1
    No = int(input("Enter the number: "))

    for i in range(1,No+1):
        fact = fact * i
        
    print(fact)




if __name__ == "__main__":
    main()