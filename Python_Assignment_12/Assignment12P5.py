#################################################################
#
#   File Name   : Assignment12P5.py
#   Description : Print N numbers in reverse order
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def DisplayReverse(No):
    for i in range(No, 0, -1):
        print(i)

def main():
    Value = int(input("Enter a number : "))
    DisplayReverse(Value)

if __name__ == "__main__":
    main()