import hashlib

# # TODO: Checking password here can lead to server errors, wouldn't it be better to do this from the frontend?

def hash_password(password):
    # Überprüft ob das Passwort die maximale Länge von 200 Zeichen nicht überschreitet
    if len(password) <= 200:
        # Konvertiere das Passwort in Bytes, bevor es gehasht wird
        password_bytes = password.encode('utf-8')
        
        # Erstelle den SHA-256-Hash des Passworts
        hashed_password = hashlib.sha256(password_bytes).hexdigest()
        
        # Gebe den gehashten Wert auf der Konsole aus
        print("SHA-256 Hash des Passworts:", hashed_password)
        
        
        return hashed_password
    else:
        
        print("Das Passwort ist zu lang. Bitte geben Sie ein Passwort mit maximal 200 Zeichen ein.")
        return None  # Oder eine andere geeignete Rückgabe, um einen Fehler anzuzeigen
