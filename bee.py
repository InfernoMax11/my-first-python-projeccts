WORDS = {"PAIR": 4,"HAIR": 4,"CHAIR": 5, "GRAPHIC": 7}

def main():
    print("Welcome to Spelling Bee!")
    print("Your letters are: A I P C R H G")

    while len(WORDS) > 0:
        print(f"{len(WORDS)} words left!")
        guess = input("Guess a word: ")
        # items() gives to us a set of both the keys and the value from a dict
        if guess == "GRAPHIC":
            WORDS.clear()
            print("You've won!\n")
        # in lets us check if some value is in dict
        if guess in WORDS.keys():
        # .keys() gives us acces to the keys of dictionairy
            points = WORDS.pop(guess)
            print(f"Good job! You scored {points} points.")
        # .clear() is another dict method which lets us remove every key from a dict
        
        print("That's the game!")
main()
UPDATED_WORDS = {"PAIR": 4,"HAIR": 4,"CHAIR": 5, "GRAPHIC": 7}

for word, score in WORDS.items():
    print(f"{word} was worth {score} point.")
