#################################################################
#
#   File Name   : Assignment14P1.py
#   Description : Lambda function to return square of a number
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

Square = lambda No : No * No    

def main():
    Value = int(input("Enter the Number : "))
    Ret = Square(Value)
    print("Square is : ",Ret)

if __name__ == "__main__":
    main()