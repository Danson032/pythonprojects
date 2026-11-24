"""
Ask the user what he is looking for, ie. speed in (km/h), distance in (m) or time in (h)
Ask the user to enter two variables, ie. speed and time, distsnce and time or speed and distance
"""
# using the formular speed = distance/ time talken
x = input("what do you want to calculate? (s,d,t): ")

if x == "s".upper():
    distance = int(input("Enter the distance: "))
    time = int(input("Enter the time: "))
    speed= distance / time
    print(f"The speed 'S' is {speed}km/h")
elif x == "d".upper():
    time = int(input("Enter the time: "))
    speed = int(input("Enter the speed: "))
    distance = speed * time
    print(f"The distance 'd'is {distance}km")
elif x == "t".upper():
    distance = int(input("Enter the distance: "))
    speed = int(input("Enter the speed: "))
    time = speed / distance
    print(f"The time 't'is {time}h")
else:
    print("invalid option try again")
