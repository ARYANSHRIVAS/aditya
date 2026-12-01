#wap for check year is leap year or not
def leapyear(year):

    if year % 400 == 0:
        print("Leap year")

    elif year % 100 == 0:
        print("Not a leap year")

    elif year % 4 == 0:
        print("Leap year")

    else:
        print("Not a leap year")


y = int(input("Enter a year: "))
leapyear(y)