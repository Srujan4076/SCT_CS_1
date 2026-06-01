# Caesar Cipher Program

def encrypt(text, shift):
    encrypted_text = ""

    for char in text:

        # Check uppercase letters
        if char.isupper():
            encrypted_text += chr((ord(char) - 65 + shift) % 26 + 65)

        # Check lowercase letters
        elif char.islower():
            encrypted_text += chr((ord(char) - 97 + shift) % 26 + 97)

        # Keep symbols/numbers unchanged
        else:
            encrypted_text += char

    return encrypted_text


def decrypt(text, shift):
    decrypted_text = ""

    for char in text:

        # Check uppercase letters
        if char.isupper():
            decrypted_text += chr((ord(char) - 65 - shift) % 26 + 65)

        # Check lowercase letters
        elif char.islower():
            decrypted_text += chr((ord(char) - 97 - shift) % 26 + 97)

        # Keep symbols/numbers unchanged
        else:
            decrypted_text += char

    return decrypted_text


# Main Program
print("=" * 50)
print("      CAESAR CIPHER ENCRYPTION ")
print("=" * 50)

while True:

    print("\nChoose an option:")
    print("1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":

        message = input("\nEnter message to encrypt: ")
        shift = int(input("Enter shift value: "))

        encrypted_message = encrypt(message, shift)

        print("\nEncrypted Message:", encrypted_message)

    elif choice == "2":

        message = input("\nEnter message to decrypt: ")
        shift = int(input("Enter shift value: "))

        decrypted_message = decrypt(message, shift)

        print("\nDecrypted Message:", decrypted_message)

    elif choice == "3":

        print("\nThank you for using Caesar Cipher Tool!")
        break

    else:
        print("\nInvalid choice! Please try again.")