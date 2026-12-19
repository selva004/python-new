def deposite(ammount , total_ammount):

    total_ammount += ammount
    return total_ammount

def withdraw(ammount , total_ammount):
    if ammount > total_ammount:
        print("Insufficent balance , lease try again....!")    
        return False
    else:
        total_ammount -= ammount
        return total_ammount        
