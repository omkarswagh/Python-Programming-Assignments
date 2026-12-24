#################################################################
#
#   File Name   : Assignment12P1.py
#   Description : Check whether a given character is vowel or consonant
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def ChkVowel(Ch):
    if len(Ch) != 1 or not Ch.isalpha():
        print("Invalid Input")
        return

    if Ch.lower() in ('a', 'e', 'i', 'o', 'u'):
        print("Vowel")
    else:
        print("Consonant")

def main():
    Value = input("Enter a character : ")
    ChkVowel(Value)

if __name__ == "__main__":
    main()