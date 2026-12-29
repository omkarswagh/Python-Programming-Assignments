#################################################################
#
#   File Name   : Assignment15P5.py
#   Description : Lambda function using reduce() to return maximum element
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

from functools import reduce

def FindMax(Data):
    if len(Data) == 0:
        return None
    return reduce(lambda A, B : A if A > B else B, Data)

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value = int(input(f"Enter element {i + 1} : "))
        Data.append(Value)

    Ret = FindMax(Data)
    if Ret is None:
        print("List is empty")
    else:
        print("Maximum element :", Ret)

if __name__ == "__main__":
    main()