import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'password'))  
sys.path.append(module_path)

from pass_hash import hash_password

password_input = input("Geben Sie Ihr Passwort ein: ")
hash_password(password_input)
