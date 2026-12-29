#################################################################
#
#   File Name   : Assignment14P7.py
#   Description : Lambda function to return True if divisible by 5 else False
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

CheckDivisibleBy5 = lambda No : ((No % 5) == 0)

def main():
    Value = int(input("Enter number to check Divisible 5 or Not : "))
    Ret = CheckDivisibleBy5(Value)

    if(Ret == True):
        print(Value,": is Divisible by 5")
    else:
        print(Value,": is Not Divisible by 5")

if __name__ == "__main__":
    main()