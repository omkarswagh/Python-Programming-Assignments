#################################################################
#
#   File Name   : Assignment10P3.py
#   Description : Print factorial of a given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def Factorial(No):
    Fact = 1
    for i in range(1, No + 1,1):
        Fact = Fact * i
    return Fact

def main():
    Value = int(input("Enter a number : "))
    Ret = Factorial(Value)
    print(Ret)

if __name__ == "__main__":
    main()