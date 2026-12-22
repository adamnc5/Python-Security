
def login_attempt():
    username ="admin"
    password = "admin"
    attempts=3
    while attempts > 0:
        user_input = input("Please enter your username: ")
        if user_input == username:
            password_input = input("Please enter your password: ")
            if password_input == password:
                print("Welcome, {}!".format(username))
                break
            else:
                if(attempts==1):
                    print("You have reached the maximum number of attempts")
                else:
                    print("Wrong password, try again")
            attempts -= 1
            continue
        else :
            if (attempts == 1):
                print("You have reached the maximum number of attempts")
            else:
                print("Wrong username, try again")
            attempts -= 1
            continue

login_attempt()