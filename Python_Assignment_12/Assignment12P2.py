#################################################################
#
#   File Name   : Assignment12P2.py
#   Description : Print all factors of a given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def DisplayFactors(No):
    if No < 0:
        No = -No

    for i in range(1, No + 1):
        if No % i == 0:
            print(i)

def main():
    Value = int(input("Enter a number : "))
    DisplayFactors(Value)

if __name__ == "__main__":
    main()