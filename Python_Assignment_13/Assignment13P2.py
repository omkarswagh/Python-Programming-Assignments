#################################################################
#
#   File Name   : Assignment13P2.py
#   Description : Accept radius of circle and print area
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def AreaCircle(Radius):
    PI = 3.14159
    return PI * Radius * Radius

def main():
    Radius = float(input("Enter radius : "))
    Ret = AreaCircle(Radius)
    print("Area of circle :", Ret)

if __name__ == "__main__":
    main()