import random
import string

Password_length = int(input("Please enter the length of the password: "))
Characters = string.ascii_letters + string.digits + string.punctuation
Password = ""

for i in range(Password_length):
    Password += random.choice(Characters)
print("Your randomly generated password for {} characters is: {}".format(Password_length, Password))