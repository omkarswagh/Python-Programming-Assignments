#################################################################
#
#   File Name   : Assignment11P3.py
#   Description : Print the sum of digits of a given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def SumDigits(No):
    if No < 0:
        No = -No

    Total = 0
    while No != 0:
        Digit = No % 10
        Total = Total + Digit
        No = No // 10

    return Total

def main():
    Value = int(input("Enter a number : "))
    Ret = SumDigits(Value)
    print(Ret)

if __name__ == "__main__":
    main()