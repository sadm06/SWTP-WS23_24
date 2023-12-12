import sys
import os

# Pfad 1 zum Interface-Modul
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  
sys.path.append(module_path)

# Pfad 2 zum Logic-Modul
module_path_2 = os.path.abspath(os.path.join('..', 'Logic', 'password'))  
sys.path.append(module_path_2)

from insert_User_pass import insert_user_password
from pass_hash import hash_password

# Beispielaufruf der Funktion aus database_operations.py
Passwort = hash_password("hashfsdsd123")
pass_hash =  Passwort
user_id = 3
valid_flag = 1

insert_user_password(pass_hash, user_id, valid_flag)
