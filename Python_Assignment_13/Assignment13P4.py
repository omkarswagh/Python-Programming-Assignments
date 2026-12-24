#################################################################
#
#   File Name   : Assignment13P4.py
#   Description : Accept one number and print its binary equivalent
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def PrintBinary(No):
    if No == 0:
        print("0")
        return

    Negative = False
    if No < 0:
        Negative = True
        No = -No

    Binary = ""
    while No > 0:
        Binary = str(No % 2) + Binary
        No = No // 2

    if Negative:
        Binary = "-" + Binary

    print(Binary)

def main():
    Value = int(input("Enter a number : "))
    PrintBinary(Value)

if __name__ == "__main__":
    main()