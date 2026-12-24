#################################################################
#
#   File Name   : Assignment11P4.py
#   Description : Print the reverse of a given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def ReverseNumber(No):
    Negative = False
    if No < 0:
        Negative = True
        No = -No

    Rev = 0
    while No != 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    if Negative:
        Rev = -Rev

    return Rev

def main():
    Value = int(input("Enter a number : "))
    Ret = ReverseNumber(Value)
    print(Ret)

if __name__ == "__main__":
    main()