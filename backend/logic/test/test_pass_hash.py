import sys
import os

# actual sys-directory
basedir = os.getcwd()

# Pfadeinstellungen anpassen
#Password_Functions Directory
password_path = os.path.abspath(os.path.join(basedir, 'password'))

from pass_hash import hash_password

password_input = input("Geben Sie Ihr Passwort ein: ")
hash_password(password_input)
