#################################################################
#
#   File Name   : Assignment11P2.py
#   Description : Count the number of digits in a given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def CountDigits(No):
    if No == 0:
        return 1

    if No < 0:
        No = -No

    Count = 0
    while No != 0:
        Count = Count + 1
        No = No // 10

    return Count

def main():
    Value = int(input("Enter a number : "))
    Ret = CountDigits(Value)
    print(Ret)

if __name__ == "__main__":
    main()