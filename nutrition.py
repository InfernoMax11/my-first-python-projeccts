fruits = {
    "Apple": 130,
    "Orange": 120,
    "Banana": 110,
    "Pineapple": 267,
    "Kiwi": 9357623301873654
}

FRUIT = input("Fruit: ")

for fruit in fruits:
    if FRUIT in fruits.keys():
        print(f"Calories: {fruits[FRUIT]}")
        break
        