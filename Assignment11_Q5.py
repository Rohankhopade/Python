def palindrome(No):

    
    reverse = 0
    while No > 0:
        digits = No % 10
        reverse = reverse * 10 + digits
        No= No // 10
    return reverse

   



def main():
    No =int(input("Enter the Number: "))

    original = No
    
    result = palindrome(No)

    if(result == original):
        print("The Given Number is palindrome: ", No)
    else:
        print("The number is not palindrome: ", No)





if __name__ == "__main__":
    main()