#################################################################
#
#   File Name   : Assignment9P4.py
#   Description : Accept one number and print its cube
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def Cube(No):
    return No * No * No

def main():
    Value = int(input("Enter a number : "))
    Ret = Cube(Value)
    print("Cube is : ",Ret)

if __name__ == "__main__":
    main()