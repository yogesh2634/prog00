current_floor = 5
requested_floor = int(input("Enter floor number: "))

if requested_floor > current_floor:
    print("Lift should go UP")
elif requested_floor < current_floor:
    print("Lift should go DOWN")
else:
    print("Stay at current floor")