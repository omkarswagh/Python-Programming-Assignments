#################################################################
#
#   File Name   : Assignment11P1.py
#   Description : Check whether a given number is prime or not
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def ChkPrime(No):
    if No <= 1:
        return False

    for i in range(2, (No // 2) + 1):
        if No % i == 0:
            return False

    return True

def main():
    Value = int(input("Enter a number : "))
    if ChkPrime(Value):
        print("Prime Number")
    else:
        print("Not a Prime Number")

if __name__ == "__main__":
    main()