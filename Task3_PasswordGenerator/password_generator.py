
import string
import secrets

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

print("\nChoose password complexity:")
print("1. Lowercase letters")
print("2. Uppercase letters")
print("3. Digits")
print("4. Symbols")

choices = input("Enter your choices (e.g. 1234): ")

characters = ""

if "1" in choices:
    characters += string.ascii_lowercase

if "2" in choices:
    characters += string.ascii_uppercase

if "3" in choices:
    characters += string.digits

if "4" in choices:
    characters += string.punctuation

if length <= 0:
    print("Error: Password length must be positive.")

elif not characters:
    print("Error: Please select at least one character type.")

else:
    password = "".join(
        secrets.choice(characters) for _ in range(length)
    )

    print("\nGenerated Password:", password)
