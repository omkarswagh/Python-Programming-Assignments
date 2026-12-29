#################################################################
#
#   File Name   : Assignment14P10.py
#   Description : Lambda function to return largest of three numbers
#   Author      : Omkar Santosh Wagh
#   Date        : 29/12/2026
#
#################################################################

def Maximum(No1, No2, No3):
    if((No1 > No2) and (No1 > No3)):
        return No1
    elif((No2 > No1) and (No2 > No3)):
        return No2
    else:
        return No3
    
def main():

    Value1 = int(input("Enter the First number : "))
    Value2 = int(input("Enter the Second number : "))
    Value3 = int(input("Enter the Third number : "))

    Ret = Maximum(Value1,Value2,Value3)
    print("Largest Number is : ",Ret)

if __name__ == "__main__":
    main()


    