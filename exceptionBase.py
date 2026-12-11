# print("hello world)
# SyntaxError = error in the syntax, wow ive forgot close the quote, yay..

# ValueError = refers to a value of the variable, cool

# NameError = means something went wrong with the name of the var, wonderfull

# try and except sare similar to if/else but in them case its check for the mistakes
# so try will do some block of code but if its not possible we can use except as else
def main():
    x = get_int("what's x? ")
    print(f"x is {x}")

def get_int(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            # pass = a tool that is useful to simply ignore whats happened
            pass
main()
# error meanings: literal = something that was typed in as input 

