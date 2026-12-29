#################################################################
#
#   File Name   : Assignment15P7.py
#   Description : Lambda function using filter() to return strings with length > 5
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

def FilterStrings(Data):
    return list(filter(lambda Str : len(Str) > 5, Data))

def main():
    Size = int(input("Enter number of strings : "))
    Data = []
    for i in range(Size):
        Value = input(f"Enter string {i + 1} : ")
        Data.append(Value)

    Ret = FilterStrings(Data)
    print("Strings with length greater than 5 :", Ret)

if __name__ == "__main__":
    main()