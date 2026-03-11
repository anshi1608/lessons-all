fruits= ["apple", "mango", "banana", "strawberry", "cherry"]

print(fruits)

print(type(fruits))

print("mango" in fruits)
print("mango" not in fruits)
print("watermelon" not in fruits)
print("watermelon" in fruits)

check= input("what fruit would you like to check? ")

if check in fruits:
    print("the fruit is in the list")
else:
    print("the fruit is not in the list")