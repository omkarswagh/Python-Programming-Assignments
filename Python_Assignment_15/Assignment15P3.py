#################################################################
#
#   File Name   : Assignment15P3.py
#   Description : Lambda function using filter() to return list of odd numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

def FilterOdd(Data):
    return list(filter(lambda No : No % 2 != 0, Data))

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value = int(input(f"Enter element {i + 1} : "))
        Data.append(Value)

    Ret = FilterOdd(Data)
    print("Odd numbers :", Ret)

if __name__ == "__main__":
    main()