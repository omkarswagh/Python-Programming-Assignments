#################################################################
#
#   File Name   : Assignment15P8.py
#   Description : Lambda function using filter() to return numbers divisible by 3 and 5
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

def FilterDivisible(Data):
    return list(filter(lambda No : (No % 3 == 0) and (No % 5 == 0), Data))

def main():
    Size = int(input("Enter number of elements : "))
    Data = []
    for i in range(Size):
        Value = int(input(f"Enter element {i + 1} : "))
        Data.append(Value)

    Ret = FilterDivisible(Data)
    print("Numbers divisible by both 3 and 5 :", Ret)

if __name__ == "__main__":
    main()