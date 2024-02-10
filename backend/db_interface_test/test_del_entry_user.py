# test script for delition of entry in user
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from del_entry_user import delete_from_user

# define user_id to delete from user table 
user_id_to_delete = 15

# Call the function with the corresponding user_id
delete_from_user(user_id_to_delete, db_path)
