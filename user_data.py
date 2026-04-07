username_list = [] #for storing the username of the user
password_list = [] #for storing the password of the user


def username_check():       #function to check if the username is already taken or not
    if username in username_list:
        print("This username is already taken. Please try another one")
    else:
        username= username_list
        print("This username is avilable. Username registered")


def password_check():       #function to check if the password is strong enough and not already taken by another user   
    if len(password) < 8:
        print("Password must be at least 8 characters long. Please try again.")
    else:
        if password not in password_list:
            password=password_list
            print("Password registered")
        else:
            print("This password is unavailable. Please try another one")