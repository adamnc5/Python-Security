import secrets
import string
def generate_password(length: int = 16):
    letters = string.ascii_letters + string.digits + string.punctuation
    password=""
    for i in range(length):
        password += secrets.choice(letters)
    return password
while True:
        try:
            length = int(input("Password length: "))
            while length < 8:
                length = int(input("Password must be at least 8 characters, try again: "))
            print(generate_password(length))
            break
        except ValueError:
            print("Password length must be an integer")