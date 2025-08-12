import random
import string

def generate_password(length):
    if length < 4:
        return "Password too short. Use at least 4 characters."

    # Character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    symbols = string.punctuation

    # Ensure at least one of each required type
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password length with random choices
    all_chars = uppercase + lowercase + digits + symbols
    password += random.choices(all_chars, k=length - 4)

    # Shuffle to avoid predictable order
    random.shuffle(password)

    return ''.join(password)

# Ask user for desired length
length = int(input("Enter password length: "))
password = generate_password(length)
print("Generated Password:", password)
