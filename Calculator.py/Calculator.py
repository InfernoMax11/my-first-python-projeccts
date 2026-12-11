# x = float(input("what's x? "))

# float in Python is the same as double in thy Swift
# and Int... well, its Int in both

# y = float(input("what's y? "))

# Here is the usage of the "f string" to farmate the output number
# print(f"{z:,}")

# z = round(x / y, 2)
# print(z)


def main():
    x = int(input("Whats x? "))
    print("x square is", square(x))

def square(n):
    return n * n

main()