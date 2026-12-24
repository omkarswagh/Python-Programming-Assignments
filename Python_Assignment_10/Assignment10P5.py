#################################################################
#
#   File Name   : Assignment10P5.py
#   Description : Print all odd numbers till the given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def DisplayOdd(No):
    for i in range(1, No + 1, 2):
        print(i)

def main():
    Value = int(input("Enter a number : "))
    DisplayOdd(Value)

if __name__ == "__main__":
    main()