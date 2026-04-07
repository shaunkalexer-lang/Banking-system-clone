from user_data import username_list, password_list,username_check, password_check



print("="*100)
print("Welcome to the Gotham city bank".center(100))
print("="*100)

print("\n"*3)



print("Please select an option from the menu below")
print("1. Create an account")
print("2. Log in to your account")

option = input("Enter the number corresponding to your choice: \n")

print("\n"*3)

if option=="2":
    login_username = input("Please enter your username: \n")
    if login_username in username_list:
        index=username_list.index(login_username)
        print("Please enter your password: \n")
        login_password =  input()
        if login_password in password_list:
            if password_list.index(login_password)==index:
                print("Login successful")
            else:
                print("Incorrect password. Please try again")
        else:
            print("Incorrect password. Please try again")
    else:
        print("This username is not registered. Please try again")
elif option=="1":
    print("Please enter your username for registration: \n")
    username = input()
    username_check()

    print("Please enter your password for registration: \n")
    password = input()
    password_check()

else:
    print("Invalid option. Please try again")

