expression = input("Expression: ")
x, y, z = expression.split(" ")
X = float(x)
Z = float(z)
match y:
    case "/" | ":":
        print(float(X / Z))
    case "*":
        print(float(X * Z))
    case "-":
        print(float(X - Z))
    case _:
        print(float(X + Z))
