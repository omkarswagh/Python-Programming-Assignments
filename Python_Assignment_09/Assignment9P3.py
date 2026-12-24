#################################################################
#
#   File Name   : Assignment9P3.py
#   Description : Accept one number and print its square
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def Square(No):
    return No * No

def main():
    Value = int(input("Enter the Number : "))
    Answer = Square(Value)
    print("Square is : ",Answer)

if __name__ == "__main__":
    main()