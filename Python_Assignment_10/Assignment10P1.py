
#################################################################
#
#   File Name   : Assignment10P1.py
#   Description : Print multiplication table of a given number
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def PrintTable(No):
    print("Table of : ", No)

    for i in range(1, 11, 1):
        Multiplication = No * i
        print(Multiplication)

def main():

    Value = int(input("Enter the Number :"))
    PrintTable(Value)

if __name__ == "__main__":
    main()
