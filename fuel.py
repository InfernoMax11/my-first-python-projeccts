def main():
    try:
        x, y = input("Fraction: ").split("/")
    except ValueError:
        return main()
    
    fuel = convert_to_int(x, y)
    if fuel[0] > fuel[1]:
        return main()

    try:
        fuel_fraction = (fuel[0] * 100) / fuel[1]
    except (ZeroDivisionError, NameError):
        return main()
    check_fraction(fuel_fraction)

def convert_to_int(X, Y):
    while True:
        try:
            return(int(X), int(Y))
        except (ValueError, NameError):
            pass

def check_fraction(F):
    if F >= 99:
        print("F... to pay respect")
    elif F <= 1:
        print("E")
    else:
        print(f"{round(F)}%")

main() 


# GOALS: acomplished!
# solve cases if )X > 4(, )X or Y is not digits(
# )make a ZeroDivision exception(, )ValueError exception(
# )whrap everything into functions(at the end)(
# )if fuel <1% output "E" if fuel > 99% output "F"(








