# test script check if username is in user table
import sys
import os

# current sys-directory
basedir = os.getcwd()

# path to db
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# path to db_interface
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from check_username import check_username_in_user_table

# username to check
username_to_check = 'google'

# call function
username_exists = check_username_in_user_table(username_to_check, db_path)
