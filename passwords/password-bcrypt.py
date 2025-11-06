import bcrypt
import sys

def generate_bcrypt_hash_demo():
    """Prompts for a password and prints the resulting bcrypt hash, showing the input."""
    try:
        # **MODIFIED LINE:** Using input() instead of getpass.getpass()
        password = input("Enter password to hash (input will be visible): ")
        
        # Passwords must be encoded to bytes for bcrypt
        password_bytes = password.encode('utf-8')

        # Generate a new salt and hash the password.
        print("\nHashing password...")
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password_bytes, salt)

        # Decode the bytes object to a string for easy copying
        hash_string = hashed_password.decode('utf-8')
        
        print("\n--- HASH GENERATED ---")
        print(f"Original Password: {password}")
        print(f"Paste this hash into your config file:")
        print(f"{hash_string}")
        print("----------------------")

    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    generate_bcrypt_hash_demo()
