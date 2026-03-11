print("welcome to BMI calculator")

weight=float(input("what is your weight in kilograms? "))
height=float(input("what is your height in meters? "))

BMI=weight/(height*height)

if (BMI<18.5):
    print("you are underweight")
elif (BMI>18.5) and (BMI<25.9):
    print("you are at a healthy weight")
elif (BMI>25.9) and (BMI<29.9):
    print("you are overweight")
elif (BMI<40) and (BMI>30):
    print("you are obese")
elif (BMI>40):
    print("you are severely obese")
    
