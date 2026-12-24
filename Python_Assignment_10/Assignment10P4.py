#################################################################
#
#   File Name   : Assignment10P4.py
#   Description : Print all even numbers till the given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def DisplayEven(No):
    for i in range(2, No + 1, 2):
        print(i)
    
def main():
    Value = int(input("Enter a number : "))
    DisplayEven(Value)

if __name__ == "__main__":
    main()