# a Libraries are the set of different functions that we can acces outside of Python language
# we can acces a library by import it
# keyword from lets us import specific funcionts from library without importing all of it --
# from random import choice
import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]:
    print("hello, my name is", arg)

# we can install "packages" which are third party libraries with thou command:
# python3 -m install (package name)