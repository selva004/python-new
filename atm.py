import calc as ca

user_dic = {
    "name": "selvaganapathy",
    "pin": 1432,
    "acco.no": 1234567890,
    "balance": 10000
}


def user_info():
    if user_dic.get("acco.no"):
        return f'''
    Account number : {user_dic["acco.no"]}
    Account holder name : {user_dic["name"]}
    Account balance : {user_dic["balance"]}
'''
    else:
        return "User information is not available!"


def check_balance():
    return user_dic["balance"]


def withdraw(ammount):
    if ammount <= 0:
        return "Please enter a valid withdrawal amount!"

    total_ammount = user_dic["balance"]

    total_ammount = ca.withdraw(ammount, total_ammount)

    if total_ammount is not False:
        user_dic["balance"] = total_ammount
        return f"Amount withdrawn successfully. Your total balance is: {total_ammount}"
    else:
        return "Insufficient balance, please check your balance!"


def deposit(ammount):
    if ammount <= 0:
        return "Please enter a valid deposit amount!"

    total_ammount = user_dic["balance"]

    total_ammount = ca.deposite(ammount, total_ammount)

    user_dic["balance"] = total_ammount

    return f"Amount deposited successfully. Your total balance is: {total_ammount}"


def main():

    print("Welcome to ATM...........")
    print("-" * 40)
    print()

    print("Please insert your card.....!")

    try:
        card_config = int(input("Please insert your card (press 1 to insert card): "))

        if card_config == 1:

            print("Card has been inserted successfully......!")

            pin = int(input("Enter your PIN: "))

            if pin == user_dic["pin"]:

                print("Welcome Mr.", user_dic["name"])
                print("Your account information...\n", user_info())

                print("Please select the option from below:")

                option_1 = input(
                    "Do you want to deposit any amount? (yes/no): "
                ).lower()

                if option_1 == "yes" or option_1 == "y":
                    d_ammont = int(input("Enter the amount to deposit: "))
                    print(deposit(d_ammont))

                option_2 = input(
                    "Do you want to check your balance? (yes/no): "
                ).lower()

                if option_2 == "yes" or option_2 == "y":
                    print("Your total balance is:", check_balance())

                option_3 = input(
                    "Do you want to withdraw any amount? (yes/no): "
                ).lower()

                if option_3 == "yes" or option_3 == "y":
                    w_ammount = int(input("Enter the amount to withdraw: "))
                    print(withdraw(w_ammount))

                print("Thank you for using our ATM services. Have a nice day!")

            else:
                print("Invalid PIN, please try again!")

        else:
            print("Please insert a valid card!")

    except ValueError:
        print("Invalid input! Please enter numbers only.")


if __name__ == "__main__":
    main()