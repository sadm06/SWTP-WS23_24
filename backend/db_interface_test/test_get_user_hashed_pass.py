# test script to retrieve user hashed password from db
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_user_hashed_pass import get_user_password_info

# sample input for user_id
user_id = '102'

# call function to retrieve user hashed password
result = get_user_password_info(user_id, db_path)

# check if result is not None and print pass_hash, valid_flag
if result:
    pass_hash, valid_flag = result
    print(f"Passwort-Hash: {pass_hash}")
    print(f"Validierungsflag: {valid_flag}")
else:
    print("Kein Eintrag gefunden.")