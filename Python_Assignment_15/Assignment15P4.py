#################################################################
#
#   File Name   : Assignment15P4.py
#   Description : Lambda function using reduce() to return addition of all elements
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

from functools import reduce

def AddAll(Data):
    if len(Data) == 0:
        return 0
    return reduce(lambda A, B : A + B, Data)

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value = int(input(f"Enter element {i + 1} : "))
        Data.append(Value)

    Ret = AddAll(Data)
    print("Addition :", Ret)

if __name__ == "__main__":
    main()