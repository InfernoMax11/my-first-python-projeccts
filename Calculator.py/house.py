name = input("whats your name? ")

G = "Gryfindor!"
S = "Slytherine!"
# match is the same as switch in Swift
match name:
    case "Harry" | "Hermione" | "Ron":
        print(G)
    case "Draco":
        print(S)
    case "Dick Dickson":
        print("Dickindorf!")
# case _: means default value, like in Swift
    case _:
        print(f"Get out of here {name} ")

