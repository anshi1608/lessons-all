num = int(input("what is your number? "))
num2 = int(input("what number do you want to divide with? "))

if (num%num2) == 0:
    print("your number is divisible by", num2)
    print("the answer is", num//num2)
else:
    print("cannot divide")