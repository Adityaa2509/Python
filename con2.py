import datetime

age = int(input("Enter you age : "))
day = datetime.datetime.now()
day = day.strftime("%A")

if age<18:
    print("$" + ("6" if day == 'Monday' else "8"))
elif age>=18:
    print("$" + ("10" if day == 'Monday' else "12"))



