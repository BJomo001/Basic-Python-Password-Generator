# 🔐 Basic Python Password Generator

A simple Python-based password generator designed to create random and secure passwords using uppercase letters, lowercase letters, numbers, and special characters.

## 📌 About the Project

The Basic Python Password Generator is a beginner-friendly Python project that demonstrates how random passwords can be generated programmatically.

The program allows users to specify their desired password length and automatically generates a random password using a combination of different character types.

It also includes an optional password strength checker that evaluates the generated password based on the presence of uppercase letters, lowercase letters, numbers, and special characters.

🎯 This project highlights the importance of creating strong passwords and introduces fundamental Python programming concepts.

## ✨ Features

- 🔑 **Random Password Generation:** Automatically generates random passwords based on the length specified by the user.
- 🔠 **Uppercase and Lowercase Letters:** Includes both uppercase and lowercase alphabetic characters.
- 🔢 **Numbers:** Incorporates numerical digits to increase password complexity.
- 🔣 **Special Characters:** Uses punctuation and special characters to improve password security.
- 📏 **Custom Password Length:** Allows users to choose their preferred password length.
- 🛡️ **Password Strength Checker:** Optionally evaluates the generated password.
- ⚠️ **Input Validation:** Ensures that the password length is a valid number and meets the minimum length requirement.
- 📊 **Strength Scoring:** Provides a password strength score out of 100 based on four character categories.
- 🐍 **Simple Implementation:** Developed using Python's built-in libraries.

## 🛠️ Technologies Used

- 🐍 Python 3
- 🎲 Python `random` module
- 🔤 Python `string` module

## 📂 Project Structure

```text
Basic-Python-Password-Generator/
│
├── Main.py
├── README.md
└── LICENSE
```

## ⚙️ Getting Started

Follow these steps to download and run the project locally.

### Prerequisites

You will need:

- Python 3 installed on your computer.
- Git installed on your computer.
- A code editor such as Visual Studio Code.

## Installation

### 1️⃣ Clone the Repository

Open your terminal or command prompt and run:

```bash
git clone https://github.com/BJomo001/Basic-Python-Password-Generator.git
```

### 2️⃣ Navigate to the Project Directory

```bash
cd Basic-Python-Password-Generator
```

### 3️⃣ Run the Program

Execute the following command:

```bash
python Main.py
```

Alternatively, use:

```bash
python3 Main.py
```

## 💻 How It Works

The password generator follows these steps:

1. 🔐 The program displays a welcome message and introduces the importance of strong passwords.
2. 📏 The user enters their desired password length.
3. ⚠️ The program validates the input to ensure it is a valid number.
4. 🛡️ The program checks that the password length is at least 8 characters.
5. 🔤 It combines uppercase letters, lowercase letters, numbers, and special characters into a character set.
6. 🎲 It randomly selects characters from the combined character set to generate a password.
7. ✨ The generated password is displayed to the user.
8. 🧭 The user can optionally choose to check the strength of the generated password.
9. 📊 The program evaluates the password and displays a strength score out of 100.

## 📸 Example Output

```text
$$ 🔐 Welcome to the Random Password Generator! 🔐 $$

🤔 Did you know that a strong password should be at least 8 characters long

🧐 And include a combination of uppercase, lowercase, numbers, and special characters?

🔐 Please enter the length of the password you wish to generate: 12

✨ Your randomly generated password for 12 characters is: X7@mP9!qL2#v

🛡️ Would you like to check the password strength? (yes/no): yes

🧭 The Password Strength is: 🟢 Strong, 100/100% requirements met.
```

*Note: The example password is illustrative. Actual passwords will be randomly generated and will vary each time the program runs.*

## ⚠️ Important Notes

- 🔢 The minimum password length is 8 characters.
- 🔠 Generated passwords use uppercase and lowercase letters.
- 🔣 Numbers and special characters are included in the available character set.
- 🛡️ The password strength checker evaluates four character categories.
- 📊 Each satisfied character category contributes 25 points to the total score.
- 🎲 The current implementation uses Python's `random` module for password generation. For passwords intended to protect real accounts, a cryptographically secure generator such as Python's `secrets` module is recommended.

## 🎓 Learning Objectives

Through this project, you will explore:

- 🐍 Basic Python programming.
- 📦 Importing and using Python modules.
- 🔤 String manipulation.
- 🎲 Random character selection.
- 🔄 Loops and conditional statements.
- 📝 User input and input validation.
- 🔐 Password generation techniques.
- 🛡️ Basic password strength evaluation.
- 📊 Boolean expressions and score calculations.

## 🛡️ Security and Best Practices

This project is developed for educational purposes and demonstrates basic password generation concepts.

When creating passwords for real-world applications:

- Use sufficiently long and unique passwords.
- Include a variety of character types.
- Avoid reusing passwords across multiple accounts.
- Consider using a trusted password manager.
- Use cryptographically secure random generation for actual account credentials.

## 🚀 Future Improvements

Potential enhancements include:

- 🔒 Integrating Python's `secrets` module for cryptographically secure password generation.
- 📋 Adding a copy-to-clipboard feature.
- 🎨 Developing a graphical user interface (GUI).
- 📏 Adding customizable character selection.
- 📊 Improving password strength evaluation.
- 💾 Allowing users to save generated passwords securely.
- 🔄 Supporting the generation of multiple passwords at once.

## 🤝 Contributing

Contributions, suggestions, and feedback are welcome!

To contribute:

1. Fork this repository.
2. Create a new branch for your changes.
3. Commit your improvements.
4. Push your branch to GitHub.
5. Open a pull request describing your changes.

## 📜 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for more information.

## 👨‍💻 Author

**BJomo001**

🐙 GitHub: [@BJomo001](https://github.com/BJomo001)

---

⭐ If you find this project interesting, consider giving the repository a star!

🔐 Learning Python. Building Password Security. Exploring Cybersecurity.
