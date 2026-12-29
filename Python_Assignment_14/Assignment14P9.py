#################################################################
#
#   File Name   : Assignment14P9.py
#   Description : Lambda function to return multiplication of two numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

Multiplication = lambda No1, No2 : No1 * No2

def main():
    Value1 = int(input("Enter the first number : "))
    Value2 = int(input("Enter the Second number : "))

    Ret = Multiplication(Value1,Value2)

    print("Multiplication is : ",Ret)

if __name__ == "__main__":
    main()