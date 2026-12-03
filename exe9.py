light = input("Enter light color: ").lower()

if light == "red":
    print("STOP")
elif light == "yellow":
    print("READY")
elif light == "green":
    print("GO")
else:
    print("Invalid color")