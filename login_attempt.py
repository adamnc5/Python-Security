
def login_attempt():
    username = "admin"
    password = "admin"
    attempts = 3
    while attempts > 0:
        user_input = input("Please enter your username: ")
        password_input = input("Please enter your password: ")
        if user_input == username and password_input == password:
            print(f"Welcome, {username}!")
            break
        attempts -= 1
        if attempts == 0:
            print("You have reached the maximum number of attempts")
        else:
            print("Invalid username or password, try again")
login_attempt()
