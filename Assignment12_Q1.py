
# def main():
#     ch = input("Enter the character: ")
#     ch =ch.lower()

#     if (ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u"):
#         print("The Given character is Vowel: ", ch)
#     else:
#         print("The Given Character is an constants: ",ch)



# if __name__ == "__main__":
#     main()





def main():
    vowel =['a','e','i','o','u',]

    ch=input("Enter the character: ")
    ch.lower()

    for i in vowel:
        if(ch == i):
            print("The Given character is Vowel: ", ch)
            break
        else:
            print("The Given Character is an constants: ",ch)
            break
            
    





if __name__ == "__main__":
    main()