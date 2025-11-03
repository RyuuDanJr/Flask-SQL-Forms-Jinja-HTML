def get_ph_value():
    while True:
        user_input = input("Enter a pH value (0-14): ")

        try:
            ph = float(user_input)
            if 0 <= ph <= 14:
                return ph
            else:
                print("pH value is out of range. Please enter a number between 0 and 14.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def classify_ph(ph):
    if 0<= ph < 3.5:
        return "a Strong Acid"
    elif 3.5 <= ph <= 6.9:
        return "a Weak Acid"
    elif ph == 7:
        return "Neutral"
    elif 7.1 <= ph <= 10.5:
        return "a Weak Base"
    else:
        return "a Strong Base"

def ph_info():
    ph = get_ph_value()
    classication = classify_ph(ph)
    print(f"The pH value {ph} is classified as: {classication}")

ph_info()


print("------------------------------------------")

print("Problem 2")


import random

random_list = []
while len(random_list) < 10:
    random_list.append(random.randint(1, 20))

print(f"Random List: {random_list}")

mean_value= sum(random_list) / len(random_list)

second_moment = sum((x - mean_value) ** 2 for x in random_list) / len(random_list)
print(f" \n Second moment: {second_moment} which is called the Variance of the data")

third_moment = sum((x - mean_value) ** 3 for x in random_list) / len(random_list)
print(f" \n Third moment: {third_moment} which is called the Skewness of the data")
print(f" \n Note if the third moment is positive the data is skewed right and if negative the data is skewed left")

fourth_moment = sum((x - mean_value) ** 4 for x in random_list) / len(random_list)
print(f"\n Fourth moment: {fourth_moment} which is called the Kurtosis of the data")
print(f"\n Note if the fourth moment is high the data has heavy tails and if low the data has light tails")