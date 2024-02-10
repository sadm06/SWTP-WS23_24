# test script to insert role for user
import sys
import os

basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# path to `logic`-folder 
password_path = os.path.abspath(os.path.join(basedir, os.pardir, 'logic', 'password'))
sys.path.append(password_path)

# path to db_interface folder
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from insert_role import update_role_in_user

# possible roles: admin, guest, user

# sample user_id and role to insert
user_id = 13
role = 'guest'

# call update_role_in_user
result = update_role_in_user(user_id, role, db_path)

# output result to console
print(result)
