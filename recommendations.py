def main():
    difficulty = input("Difficult or Casual? ")

    if not (difficulty == "Difficult" or difficulty == "Casual"):
        print("Enter a valid difficulty")
        # return means this is the end of our program in this particular case
        return

    players = input("Multiplayer or Single-player? ")

    if not (players == "Multiplayer" or players == "Single-player"):
        print("Enter a valid number af players")
        return

    if difficulty == "Difficult" and players == "Multiplayer":
         recommend("Poker")
    elif difficulty == "Difficult" and players == "Single-player":
         recommend("Klondike")
    elif difficulty == "Casual" and players == "Multiplayer":
       recommend("Hearts")
    else:
         recommend("Clock")

def recommend(game):
    print(f"you might like {game}")

main()
