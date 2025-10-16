# METRIC   BMI = weight(kg) / height(m)^2
# IMPERIAL BMI = 703 * weight(lbs) / height(in)^2

system = input("Metric or Imperial (M/I)? ").capitalize()
if system == 'M':
    while True:
        try:
            weight = int(input("Enter your weight in kg: "))
        except ValueError:
            print ("Enter a number")
        else:
            break
    while True:
        try:
            height = int(input("Enter your height in cm: "))
        except ValueError:
            print ("Enter a number")
        else:
            break
    BMI = weight / (height / 100)**2
    print(f"Your BMI is {BMI:.2f}.")
    if BMI > 0:
        if BMI < 18.5:
            print("You are underweight.")
        elif 18.5 <= BMI <= 24.9:
            print("You are healthy.")
        elif 25.0 <= BMI <= 29.9:
            print("You are overweight.")
        else:
            print("You are obese.")
    else:
        print("Enter valid inputs")
elif system == 'I':
    while True:
        try:
            weight = int(input("Enter your weight in lbs: "))
        except ValueError:
            print ("Enter a number")
        else:
            break
    while True:
        try:
            height = int(input("Enter your height in inches: "))
        except ValueError:
            print ("Enter a number")
        else:
            break
    BMI = (703 * weight) / height**2
    print(f"Your BMI is {BMI:.2f}.")
    if BMI > 0:
        if BMI < 18.5:
            print("You are underweight.")
        elif 18.5 <= BMI <= 24.9:
            print("You are healthy.")
        elif 25.0 <= BMI <= 29.9:
            print("You are overweight.")
        else:
            print("You are obese.")
    else:
        print("Enter valid inputs")
else: 
    print("Please enter a valid input.")