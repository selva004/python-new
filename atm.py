import calc as ca

user_dic = {
        "name" : "selvaganapathy",
        "pin" : 1432,
        "acco.no" : 12345678901,
        "balance" : 10000
    }

def user_info():
    if user_info and user_dic.get("acco.no"):
        return f'''
        Account number : {user_dic["acco.no"]},
        Account holder name : {user_dic["name"]},
        Account balance : {user_dic["balance"]}\n
        '''
    else:
        return "user information is not available.......!"


def check_balance():
    return user_dic["balance"]

def withdraw(amount , total_amount = user_dic["balance"]):
    total_amount = user_dic["balance"]
    total_amount = ca.withdraw(amount, total_amount)
    if total_amount is not False:
        user_dic["balance"] = total_amount
        return f"Amount  has been withdraw sucessfully, your total balance is : {total_amount}"
    else:
        return "Insufficent balance, please check your balance ......!"

def deposit(amount , total_amount = user_dic["balance"]):
    total_amount = ca.deposit(amount , total_amount)
    user_dic["balance"] = total_amount
    return total_amount

def main():


    print("Welcome to ATM...........")
    print("-"*40)
    print()
    print("Please insect your card.....!")
    card_config = int(input("Please inset your card (press 1 to insert card) : "))

    if card_config == 1:
        print("Card has been inserted successfully......!")
        pin = int(input("Enter your pin : "))

        if pin == user_dic["pin"]:

            print("Welcome Mr. ", user_dic["name"])
            print("your account infos...\n", user_info())

            print("Please select the option from the below: ")
            option_1 = input("Do you want to deposit any amount?  (yes/no) : ").lower()
            if option_1 == "yes" or option_1 == "y":
                d_ammont = int(input("Enter the amount to deposit :  "))
                print("amount has been deposit successfully, your total balance is : ",deposit(d_ammont))

            option_2 = input("Do you want to check your balance? (yes/no) : ").lower()
            if option_2 == "yes" or option_2 == "y":
                print("your total balance is : ", check_balance())

            option_3 = input("Do you want to withdraw any amount? (yes/no) :  ").lower()
            if option_3 == "yes" or option_3 == "y":
                w_amount = int(input("Enter the amount to withdraw :  "))
                print(withdraw(w_amount))

            print("Thank you using our ATM services, have a nice day.........!")
        else:
            print("Invalid pin, please try again..........!")
    else:
        print("Please insert valid card..........!")        




if __name__ == "__main__":
    main()