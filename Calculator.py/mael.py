def main():
    mealTime = convert(input("What's the time? "))

    if mealTime > 7 and mealTime < 8:
        print("Breakfaast Time!")
    elif mealTime > 12 and mealTime < 13:
        print("Lunch Time!")
    elif mealTime > 18 and mealTime < 19:
        print("Dinner Time!")
    else:
        print("Close the damn fridge!")

def convert(time):
    Time = time.replace(":",".")
    x, y = Time.split(".")
    X = float(x)
    Y = float(y)
    z = X + Y / 60
    return z

main()