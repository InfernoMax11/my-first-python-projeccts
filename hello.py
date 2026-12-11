# input in Python is the way to gain information from the user

# there are 2 ways of writing quotes inside quotes
# print('hello, "friend"')
# print("hello, \"friend\"")

# end="" determines what print() adds at the end of its output
# sep="" determines what is placed between multiple print() arguments

# Ask user for their name
# name = input("whats your damn name? ").strip().title()

# Split user's name into first name and last name
# first, last = name.split(" ")

# say hello to user
# print(f"Hello, {last}")

# here's the way of writing your own functions in Python
# And just like in Swift we can put parameters inside the function's paranthecees
# and then assign some sort of variable to it
def main():
    name = input("Whats your name? ")
    hello(name)

def hello(to="world"):
    print("hello,", to)

# Functions are taking inputs, and produces outputs
hello()
main()

# here some commands for terminal(Command Line Interface)
# control + L - clear the terminal window
# ls - list all files
# cp - create copy of the file, also "name of the file .." removes file from folder
# cd - change directory
# mv - rename the file
# rm - delete file from foldder
# mkdir - create folder
# rmdir - delete folder
