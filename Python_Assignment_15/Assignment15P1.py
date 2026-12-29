#################################################################
#
#   File Name   : Assignment15P1.py
#   Description : Lambda function using map() to return list of squares
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

def SquareList(Data):
    return list(map(lambda No : No * No, Data))

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value = int(input(f"Enter element {i + 1} : "))
        Data.append(Value)

    Ret = SquareList(Data)
    print("List of squares :", Ret)

if __name__ == "__main__":
    main()