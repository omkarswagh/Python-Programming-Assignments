
#################################################################
#
#   File Name   : Assignment10P2.py
#   Description : Print sum of first N natural numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def Addition(No):
    Sum = 0
    for i in range(1, No + 1, 1):
        Sum = Sum + i
    return(Sum)

def main():

    Value = int(input("Enter the Number :"))
    Answer = Addition(Value)
    print("Sum of All Numbers : ", Answer)

if __name__ == "__main__":
    main()
