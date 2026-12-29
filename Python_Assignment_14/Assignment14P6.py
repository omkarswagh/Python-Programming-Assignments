#################################################################
#
#   File Name   : Assignment14P6.py
#   Description : Lambda function to return True if number is odd else False
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################


CheckOdd = lambda No : ((No % 2) != 0)

def main():
    Value = int(input("Enter the Number : "))

    Ret = CheckOdd(Value)
    if(Ret == True):
        print(Value,": is Odd Number")
    else:
        print(Value,": is Even Number")

if __name__ == "__main__":
    main()