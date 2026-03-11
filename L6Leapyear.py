year=int(input("Enter are year. "))

if (year%4) == 0:
    if (year%400) == 0:
        print("the year is a leap year")
    
    elif (year%100) == 0:
        print("the year is not a leap year")
    else:
        print("it is a leap year")
else:
    print("it is not a leap year")
