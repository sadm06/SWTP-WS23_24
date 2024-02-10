# test script to insert into a new User password in table User_password
import sys
import os

basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# path to logic folder
password_path = os.path.abspath(os.path.join(basedir, os.pardir, 'logic', 'password'))
sys.path.append(password_path)

# path to db_interface folder
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

# import from logic folder and db_interface the functions to be tested
from insert_User_pass import insert_user_password
from pass_hash import hash_password

# sample data to test the function insert_user_password in db_interface
Passwort = hash_password("test1")
pass_hash =  Passwort
user_id = 102
valid_flag = 1

# call the function insert_user_password with sample data
insert_user_password(pass_hash, user_id, valid_flag, db_path)
