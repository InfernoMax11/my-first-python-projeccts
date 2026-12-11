items = [] 
try:
    while True:
        item = str(input(""))
        if item.isdigit():
            pass
        else:
            items.append(item.upper())
except EOFError:
    for Item in sorted(set(items)):
        count = items.count(Item)
        print(count, Item)
        
        