username_list = []
password_list = []

def username_check():
    if username in username_list:
        print("This username is already taken. Please try another one")
    else:
        username= username_list
        print("This username is avilable. Username registered")