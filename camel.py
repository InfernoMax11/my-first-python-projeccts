camelCase = input("camelCase: ")
for _ in camelCase:
    if _.isupper():
         print("_",end="")
         print(_.lower(),end="")
    else:
         print(_.lower(), end="")
       
