num = int(input("enter the number of people. "))

if num == 1:
    print("small or regular")
elif num == 2:
    print("double")
elif num > 2 and num < 5:
    print("family pack")
elif num>4 and num<7:
    print("happiness pack")
elif num >6:
    choice=input("please pick from small or regular, double, family pack or happines pack ")
    print("you have chosen", choice) 
