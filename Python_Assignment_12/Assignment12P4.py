#################################################################
#
#   File Name   : Assignment12P4.py
#   Description : Print N numbers starting from 1
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def DisplayNumbers(No):
    for i in range(1, No + 1):
        print(i)

def main():
    Value = int(input("Enter a number : "))
    DisplayNumbers(Value)

if __name__ == "__main__":
    main()