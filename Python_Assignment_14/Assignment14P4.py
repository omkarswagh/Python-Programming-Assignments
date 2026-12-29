#################################################################
#
#   File Name   : Assignment14P4.py
#   Description : Lambda function to return minimum of two numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

Minimum = lambda No1, No2 : No1 if (No1 < No2) else No2

def main():
    Value1 = int(input("Enter the First Number : "))
    Value2 = int(input("Enter the Second Number : "))

    Ret = Minimum(Value1,Value2)

    print("Minimum Number is : ",Ret)

if __name__ == "__main__":
    main()