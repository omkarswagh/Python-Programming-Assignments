#################################################################
#
#   File Name   : Assignment9P5.py
#   Description : Check whether a number is divisible by 3 and 5
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def ChkDivisible(No):
    if ((No % 3 == 0) and (No % 5 == 0)):
        return True
    else:
        return False

def main():
    Value = int(input("Enter a number : "))
    Return = ChkDivisible(Value)

    if(Return == True):
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

if __name__ == "__main__":
    main()