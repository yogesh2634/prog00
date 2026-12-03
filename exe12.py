age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter number of days worked: "))

if 18 <= age < 30:
    wage = 700 if gender == "M" else 750
elif 30 <= age <= 40:
    wage = 800 if gender == "M" else 850
else:
    wage = 0

if wage == 0:
    print("Invalid age")
else:
    print("Total Wages =", wage * days)