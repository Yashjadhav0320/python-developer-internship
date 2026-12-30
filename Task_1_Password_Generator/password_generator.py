
import secrets
import string


def generate_password(length):
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    # Ensure at least one character from each category
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    all_characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    for _ in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Securely shuffle the password
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def main():
    print("=" * 40)
    print("       PASSWORD GENERATOR")
    print("=" * 40)

    while True:
        try:
            length = int(input("\nEnter password length (minimum 4): "))

            if length < 4:
                print("Please enter at least 4.")
                continue

            password = generate_password(length)

            print("\nGenerated Password:", password)

            again = input(
                "\nGenerate another password? (yes/no): "
            ).strip().lower()

            if again not in ("yes", "y"):
                print("Thank you for using Password Generator!")
                break

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
