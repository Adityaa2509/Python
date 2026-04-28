percentage = int(input("Enter your percentage : "));

if(percentage>100 or percentage<0):
    print("Invalid percentage")
    exit()

if percentage>=90 and percentage<=100:
    print("A")
elif percentage>=80 and percentage<=89:
    print("B")
elif percentage>=70 and percentage<=79:
    print("C")
elif percentage>=60 and percentage<=69:
    print("D")
else:
  print("F")


