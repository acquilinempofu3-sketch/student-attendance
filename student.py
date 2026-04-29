students = ["Acquiline", "Emma", "Patience", "Sally"]

name = input("Enter student name: ")

if name in students:
    print(name, "Welcome!")
else:
    print(name, " is absent")