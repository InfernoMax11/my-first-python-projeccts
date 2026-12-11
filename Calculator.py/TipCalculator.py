def main():
    dollars = dollarsToFloat(input("How much was the meal? "))
    percent = percentsToFloat(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

def dollarsToFloat(d):
    D = d.replace("$","")
    DFloat = float(D)
    return DFloat

def percentsToFloat(p):
    P = p.replace("%","")
    PFloat = float(P) / 100
    return PFloat 

main()