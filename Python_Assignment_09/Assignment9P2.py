#################################################################
#
#   File Name   : Assignment9P2.py
#   Description : Accept two numbers and print the greater number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def CheckGreater(No1,No2):
    if(No1 > No2):
        print(No1," : is Greater Number")
    else:
        print(No2," : is Greater Number")

def main():
    Value1 = int(input("Enter the First Number : "))
    Value2 = int(input("Enter the Second Number : "))

    CheckGreater(Value1,Value2)

if __name__ == "__main__":
    main()