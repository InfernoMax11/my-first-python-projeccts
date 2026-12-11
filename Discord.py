def main():
    BUNKERS = [
        {"Alpha": ["Machete", "Bone Crusher", "Wooden Spear"]},
        {"Charlie": ["Grenade Launcher", "FN Scar", "AK-47"]},
        {"Bravo": ["M16", "Katana", "Shotgun"]}
    ]
    question = input("So whats up? where you going?\n ")
    if question.endswith("bunker"):
        determineBunker = str(input("Oh nice, and which?\n "))
        bunkerCheck(determineBunker, BUNKERS)
    elif question.endswith(("farm","farming")):
        determineResource = str(input("okay, what you farming?\n "))
        calculateTools(determineResource)
        
def bunkerCheck(B,Bunkers):
    Delimeter = ", "
    if B.endswith("Alpha"):
        print(f"i would recomend u {Delimeter.join(Bunkers[0]["Alpha"])}")
    elif B.endswith("Charlie"):
        print(f"u should take {Delimeter.join(Bunkers[1]["Charlie"])}")
    elif B.endswith("Bravo"):
        print(f"try {Delimeter.join(Bunkers[2]["Bravo"])}")

def calculateTools(R):
    if R.endswith(("wood","stone")):
        numberOfResources = float(input("How much?\n "))
        print(f"you would need {numberOfResources / 20} axes/pickaxes")

main()