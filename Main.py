import random
import string

print("$$  🔐 Welcome to the Random Password Generator! 🔐  $$")
print("🤔 Did you know that a strong password should be at least 8 characters long")
print("🧐 And include a combination of uppercase, lowercase, numbers, and special characters?")

User_input = input("🔐 Please enter the length of the password you wish to generate: ")

if not User_input.isdigit():      
    print("❌ Error! Please enter a valid number for the password length.")
    
else:
    
    Password_length = int(User_input)
    if Password_length < 8:
        print(
               "⚠️ Error! Password length must be at least 8 characters, for security reasons."
        )
    else:
        characters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(
            random.choice(characters) for _ in range(Password_length)
        )

        print("✨ Your randomly generated password for {} characters is:{}".format(Password_length, password))

        
        check_strength = (
            input("🛡️ Would you like to check the password strength? (yes/no): ")
            .strip()
            .lower()
        )

        if check_strength in ("yes", "y"):
            has_upper = any(char.isupper() for char in password)
            has_lower = any(char.islower() for char in password)
            has_digit = any(char.isdigit() for char in password)
            has_special = any(char in string.punctuation for char in password)

            score = sum([has_upper, has_lower, has_digit, has_special]) * 25

            if score == 100:
                grade = "🟢 Strong,"
            elif score == 75:
                grade = "🟡 Medium"
            elif score == 50:
                grade = "🟠 Weak,"
            else:
                grade = "🔴 Very Weak,"

            print("🧭 The Password Strength is: {} {}/100% requirements met.".format(grade, score))
        else:   
            print("👋 Okay, skipping strength check!")
