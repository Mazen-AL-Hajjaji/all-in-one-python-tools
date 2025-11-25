def caesar_encrypt(message, key, direction=1):
    """
    Vigenère cipher encryption/decryption.
    
    Args:
        message: Text to encrypt/decrypt
        key: Encryption key (repeated cyclically)
        direction: 1 for encrypt, -1 for decrypt
    
    Returns:
        Encrypted or decrypted message
    """
    key_index = 0
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    final_message = ''

    for char in message.lower():
        if not char.isalpha():
            # Keep non-alphabetic characters unchanged
            final_message += char
        else:
            # Use key character cyclically (wrap around if key is shorter than message)
            key_char = key[key_index % len(key)]
            key_index += 1
            offset = alphabet.index(key_char)
            index = alphabet.find(char)
            # Shift character by key offset (forward for encrypt, backward for decrypt)
            new_index = (index + offset * direction) % len(alphabet)
            final_message += alphabet[new_index]
    return final_message

def encrypt_message(message, key):
    """Encrypt a message using Vigenère cipher."""
    return caesar_encrypt(message, key)

def decrypt_message(message, key):
    """Decrypt a message using Vigenère cipher."""
    return caesar_encrypt(message, key, -1)

def get_valid_message_and_key(prompt_message, prompt_key):
    """
    Get and validate message and key from user.
    Returns (None, None) if validation fails.
    """
    message = input(prompt_message).lower()
    key = input(prompt_key).lower().replace(" ", "")  # Remove spaces from key

    if not message or not key:
        print("ERROR! Message and key cannot be empty.")
        return None, None
    if not key.isalpha():
        print("ERROR! Key must only contain letters.")
        return None, None
    return message, key


def main():
    """Main encryption/decryption application loop."""
    print("\n=== Welcome to the Encrypting/Decrypting app ===\n")
    while True:
        what_to_do = input('Enter (E) to start encrypting your message...\nEnter (D) to decrypting your message...\nEnter (Q) for quitting...\n').lower().strip()

        if what_to_do == 'e':
            print("\nLet's start encrypting your message")
            message, key = get_valid_message_and_key("Enter your message: ", "Enter the key(WITHOUT SPACES): ")
            if message is None or key is None:
                continue
            encrypted = encrypt_message(message, key)
            print(f"\nEncrypting your message has done!\nYour encrypted message is: \n{encrypted}\n")
        elif what_to_do == 'd':
            print("\nLet's start decrypting your message")
            message, key = get_valid_message_and_key("Enter your encrypted message: ", "Enter the key(WITHOUT SPACES): " )
            if message is None or key is None:
                continue

            decrypted = decrypt_message(message, key)
            print(f"\nDecrypting your message has done!\nYour decrypted message is: \n{decrypted}\n")
        elif what_to_do == "q":
            print("=== Going back ===")
            break
        else:
            print("\nERROR! Invalid choice choose a valid choice\n")
            continue

if __name__ == "__main__":
    main()