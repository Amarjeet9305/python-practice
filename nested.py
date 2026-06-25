age = int(input("Enter your age"))

license = input("Do you have a license (yes/no)?")

if age >= 20:
    if license.lower() == "yes":
        print("You can drive.")
    else:
        print("You need first make a driving license")
else:
    print("You are under age")            