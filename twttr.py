vowels = ["A","E","O","I","U","a","e","o","i","u"]
npt = input("input: ")
print("output: ", end="")
for letter in npt:
    if letter in vowels:
        letter.replace(f"{letter}","")
    else:
        print(letter, end="")
