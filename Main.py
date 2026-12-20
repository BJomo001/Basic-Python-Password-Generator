import random
import string

Password_length = int(input("Please enter the length of the password: "))
Characters = string.ascii_letters + string.digits + string.punctuation
Password = ""

for i in range(Password_length):
    Password += random.choice(Characters)
    
if Password_length.isadigit():     
 print("Your randomly generated password for {} characters is: {}".format(Password_length, Password))
elif Password_length < 8:
    print("Error! Password length must be at least 8 characters, for security reasons.")
else:
    print("Error! Please enter a valid number for the password length.")   