#################################################################
#
#   File Name   : Assignment15P6.py
#   Description : Lambda function using reduce() to return minimum element
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

from functools import reduce

def FindMin(Data):
    if len(Data) == 0:
        return None
    return reduce(lambda A, B : A if A < B else B, Data)

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value = int(input(f"Enter element {i + 1} : "))
        Data.append(Value)

    Ret = FindMin(Data)
    if Ret is None:
        print("List is empty")
    else:
        print("Minimum element :", Ret)

if __name__ == "__main__":
    main()