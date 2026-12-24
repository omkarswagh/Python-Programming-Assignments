#################################################################
#
#   File Name   : Assignment12P3.py
#   Description : Print addition, subtraction, multiplication and division
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def Arithmetic(No1, No2):
    
    print("Addition       :", No1 + No2)
    print("Subtraction    :", No1 - No2)
    print("Multiplication :", No1 * No2)
    if No2 != 0:
        print("Division       :", No1 / No2)
    else:
        print("Division       : Cannot divide by zero")

def main():
    Value1 = float(input("Enter first number : "))
    Value2 = float(input("Enter second number : "))
    Arithmetic(Value1, Value2)

if __name__ == "__main__":
    main()