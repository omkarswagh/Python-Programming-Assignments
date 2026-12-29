#################################################################
#
#   File Name   : Assignment15P2.py
#   Description : Lambda function using filter() to return list of even numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

def FilterEven(Data):
    return list(filter(lambda No : No % 2 == 0, Data))

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value = int(input(f"Enter element {i + 1} : "))
        Data.append(Value)

    Ret = FilterEven(Data)
    print("Even numbers :", Ret)

if __name__ == "__main__":
    main()