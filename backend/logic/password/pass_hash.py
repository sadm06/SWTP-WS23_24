# Function to hash passwords
import hashlib

def hash_password(password):
    # Checks whether the password does not exceed the maximum length of 200 characters
    if len(password) <= 200:
        # Convert the password to bytes before it is hashed
        password_bytes = password.encode('utf-8')
        
        # Create the SHA-256 hash of the password
        hashed_password = hashlib.sha256(password_bytes).hexdigest()
        
        # Output the hashed value on the console
        print("SHA-256 Hash des Passworts:", hashed_password)
        
        # Return the hashed value
        return hashed_password
    else:
        # Output an error message if the password exceeds the maximum length
        print("Das Passwort ist zu lang. Bitte geben Sie ein Passwort mit maximal 200 Zeichen ein.")
        # Return None if the password exceeds the maximum length
        return None  