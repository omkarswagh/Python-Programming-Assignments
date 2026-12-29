#################################################################
#
#   File Name   : Assignment14P2.py
#   Description : Lambda function to return cube of a number
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

Cube = lambda No : No * No * No    

def main():
    Value = int(input("Enter the Number : "))
    Ret = Cube(Value)
    print("Cube is : ",Ret)

if __name__ == "__main__":
    main()