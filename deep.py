def checkTheAnswer():
    answer = (input("What is the Answer to the Great Question Of Life, the Universe and Everything? "))
    if answer in ("42", "Forty two", "Forty-two"):
        print("Yes")
    else:
        print("No")

checkTheAnswer()