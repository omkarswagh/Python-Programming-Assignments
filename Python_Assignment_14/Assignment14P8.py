#################################################################
#
#   File Name   : Assignment14P8.py
#   Description : Lambda function to return addition of two numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

Addition = lambda No1, No2 : No1 + No2

def main():
    Value1 = int(input("Enter the first number : "))
    Value2 = int(input("Enter the Second number : "))

    Ret = Addition(Value1,Value2)

    print("Addition is : ",Ret)

if __name__ == "__main__":
    main()