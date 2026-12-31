#program that prompts the user to insert a coin, one at a time, each time informing the user of the amount due. Once the user has inputted at least 50 cents, output how many cents in change the user is owed. Assume that the user will only input integers, and ignore any integer that isn’t an accepted denomination.
def coke():
    amount_due = 50
    while amount_due > 0:
        print(f"Amount due: {amount_due} cents")
        coin = int(input("Insert coin : "))
        if coin in [5, 10, 25]:
            amount_due -= coin
        
    
    change = -amount_due
    print(f"Change owed: {change} ")

coke()