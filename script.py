# variable to determine number  of times the user has.
attempt = 3

# this is to show the computer the correct password
correct_password = "password123"
#this is to show the number of attempts left
for i in range(attempt):
    passwordinput = input("enter your  password;") # allow the user to enter their password

    if passwordinput == correct_password:
        print("correct password") # to inform the user that, the password entered is correct

    else:
        print("wrong password") # to inform the user that they have entered wrong password

    if i < attempt - 1 :
        print(f"You have {attempt - i - 1} attempt remaining") # to let the user know the number of attempt left

else:
    print("you have exceeded your limit. ") #to let the user know that they have tried more than supposed to


