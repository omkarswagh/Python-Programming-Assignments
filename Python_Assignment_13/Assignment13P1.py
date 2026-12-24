#################################################################
#
#   File Name   : Assignment13P1.py
#   Description : Accept length and width of rectangle and print area
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def AreaRectangle(Length, Width):
    return Length * Width

def main():
    
    Length = float(input("Enter length : "))
    Width = float(input("Enter width : "))
    Ret = AreaRectangle(Length, Width)
    print("Area of rectangle :", Ret)

if __name__ == "__main__":
    main()