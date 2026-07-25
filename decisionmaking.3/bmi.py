"""
height_in_cm
weight_in_kg

BMI = weight_in_kg / (height_in_meter^2)

"""

height_in_cm = int(input("Enter height in cm:"))

weight_in_kg = int(input("Enter weight in kg:"))

height_in_meter = height_in_cm/100

bmi = weight_in_kg / (height_in_meter**2)

bmi = round(bmi)


if bmi<19:

    print("Under weight")

elif bmi in range(19,25):

    print("Healthy weight")

elif bmi in range(25,30):

    print("Over weight")

else:

    print("obese") 