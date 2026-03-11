cycle1 = 10
cycle2 = 20
cycle3 = 30

avgspeed = ((cycle1 + cycle2 + cycle3)/3)
print("avg speed is", avgspeed)

if avgspeed>cycle1:
    print("cycle 1 is slower than avg speed")
elif avgspeed>cycle2:
    print("cycle 2 is slower than avg speed")
elif avgspeed>cycle3:
    print("cycle 3 is slower than avg speed")