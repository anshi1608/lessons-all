name= input("what is your name? ")

vowels= ["a", "e", "i", "o", "u"]
count = 0

if vowels in name:
    if "a" in name:
        count = +1
    if "e" in name:
        count= +1
    elif "i" in name:
        count= +1
    elif "o" in name:
        count= +1
    elif "u" in name:
        count= +1
    print("there are", count, "vowels in your name")
else:
    print("there are no vowels in your name")
