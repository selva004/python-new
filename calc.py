def deposit(amount , total_amount):

    total_amount += amount
    return total_amount

def withdraw(amount , total_amount):
    if amount > total_amount:
        print("Insufficent balance , lease try again....!")    
        return False
    else:
        total_amount -= amount
        return total_amount        
