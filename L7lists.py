num1= [1, 2, 3, 4, 5]
num2= [1, 2, 3, 4, 5]

num3=num1
print(num1 in num3)
print(num1 not in num3)
print (num3 in num1)
print (num3 not in num1)

sent= input("enter a sentence ")
let =input("choose a letter" )
if let in sent:
    print("there is a", let, "in the sentence")
else:
    print("there is no", let, "in the sentence")