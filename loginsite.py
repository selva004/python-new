print("Register in the DevOps site.")

def register(user_name, password):
    print(f"{user_name}, you have successfully registered on the DevOps site. You can now log in to the site.")

user_name = input("Enter your user name: ").lower()
password = input("Enter your password: ")

register(user_name, password)
def login():
    login_user = input("Enter your user name: ").lower()
    login_password = input("Enter your password: ")
    if user_name == login_user and password == login_password:
            print(f"Welcome {user_name} You have successfully logged in.")
    else:
             print("Login failed. Please check your username and password.")
             login()
print("\nWelcome to the DevOps Site!")    
login()