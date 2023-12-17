import sys
import os

basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

#Directory for Password_Functions
password_path = os.path.abspath(os.path.join(basedir, os.pardir, 'logic', 'password'))
sys.path.append(password_path)

# Pfad zum `interface`-Verzeichnis hinzufügen
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from insert_User_pass import insert_user_password
from pass_hash import hash_password


# Beispielaufruf der Funktion aus database_operations.py
Passwort = hash_password("9993test39499")
pass_hash =  Passwort
user_id = 3
valid_flag = 1

insert_user_password(pass_hash, user_id, valid_flag, db_path)
