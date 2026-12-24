#################################################################
#
#   File Name   : Assignment13P5.py
#   Description : Accept marks and display grade
#   Author      : Omkar Santosh Wagh
#   Date        : 24/12/2026
#
#################################################################

def DisplayGrade(Marks):
    if Marks < 0 or Marks > 100:
        print("Invalid Marks")
    elif Marks >= 75:
        print("Distinction")
    elif Marks >= 60:
        print("First Class")
    elif Marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    Value = float(input("Enter marks : "))
    DisplayGrade(Value)

if __name__ == "__main__":
    main()