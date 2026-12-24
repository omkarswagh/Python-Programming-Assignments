#################################################################
#
#   File Name   : Assignment13P3.py
#   Description : Check whether a given number is perfect or not
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def ChkPerfect(No):
    if No <= 0:
        return False

    Total = 0
    for i in range(1, (No // 2) + 1):
        if No % i == 0:
            Total = Total + i

    return Total == No

def main():
    Value = int(input("Enter a number : "))
    if ChkPerfect(Value):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()