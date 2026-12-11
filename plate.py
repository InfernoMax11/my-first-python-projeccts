def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("valid")
    else:
        print("invalid")

def is_valid(S):
    # as it fucking turns out we can not only split a damn str, but slice it too!
    # how to slice = nameOfVariable[startPoint:endPoint]
    if S[0:2].isalpha():
        for index, letter in enumerate(S):
            if letter.isdigit():
                first_digit = check_first_digit(letter)
                if first_digit == True:
                    SliceFromDigit = S[index:]
                    for symbol in SliceFromDigit:
                       if symbol.isalpha():
                            return False  
                    break
                else:
                    return False             
    if (len(S) > 1 and len(S) < 7) and S.isalnum() and S.isupper():
        return True
    else:
        return False
    
def check_first_digit(D):
    if D == "0":
        return False
    else:
        return True

main()
# rules:
# must start with a least 2 letters
# minimum 2 number/letter maximum 6
# numbers cannot be used in the middle, only after all letters, first cannot be 0
# no other symbols are allowed
