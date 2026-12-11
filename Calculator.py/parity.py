def main():
    x = int(input("whats x? "))
    if isEven(x):
        print("even")
    else:
        print("odd")

def isEven(number):
    # 2 versions of exact same thing
    # return True if number % 2 == 0 else False
    return number % 2 == 0
main()