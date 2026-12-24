#################################################################
#
#   File Name   : Assignment11P5.py
#   Description : Check whether a given number is palindrome
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def ChkPalindrome(No):
    if No < 0:
        return False

    Temp = No
    Rev = 0
    while No != 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    return Temp == Rev

def main():
    Value = int(input("Enter a number : "))
    if ChkPalindrome(Value):
        print("Palindrome")
    else:
        print("Not a Palindrome")

if __name__ == "__main__":
    main()
