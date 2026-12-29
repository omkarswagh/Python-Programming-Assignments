#################################################################
#
#   File Name   : Assignment14P3.py
#   Description : Lambda function to return maximum of two numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

Maximum = lambda No1, No2 : No1 if (No1 > No2) else No2

def main():
    Value1 = int(input("Enter the First Number : "))
    Value2 = int(input("Enter the Second Number : "))

    Ret = Maximum(Value1,Value2)

    print("Maximum Number is : ",Ret)

if __name__ == "__main__":
    main()