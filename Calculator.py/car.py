for i in range(3):
    print("Meow")
# Pythonic way of writing for loops in case we dont need the variable
for _ in range(3):
    print("meow")

print("Meow\n" * 3, end="")
#----------------------------------------------------
def main():
    number = getNumber()
    meow(number)

def getNumber():
    while True:
        n = int(input("What's n? " ))
        if n > 0:
            return n

def meow(n):
    for _ in range(n):
        print("Meow")

main()