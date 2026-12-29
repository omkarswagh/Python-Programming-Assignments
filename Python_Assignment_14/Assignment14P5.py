#################################################################
#
#   File Name   : Assignment14P5.py
#   Description : Lambda function to return True if number is even else False
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

CheckEven = lambda No : ((No % 2) == 0)

def main():
    Value = int(input("Enter the Number : "))

    Ret = CheckEven(Value)
    if(Ret == True):
        print(Value,": is Even Number")
    else:
        print(Value,": is Odd Number")

if __name__ == "__main__":
    main()