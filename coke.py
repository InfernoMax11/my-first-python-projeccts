amountDue = 50
while amountDue != 0:
    print(f"amount due: {amountDue}")
    coin = int(input("coin inserted: "))
    if coin in (5,10,25):
        amountDue = amountDue - coin
    if amountDue < 0:
        print(f"change owed: {amountDue + coin}")
        break
    elif amountDue == 0:
        print("change owed: 0")
