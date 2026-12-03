def signup(username, password):
    if username == "" or len(password) < 6:
        return "Invalid Signup"
    return "Signup Successful"

username = input("Enter username: ")
password = input("Enter password: ")

print(signup(username, password))