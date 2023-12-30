import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

user_data = [
             #(1, 1, 1, 1, 'Max', 'Mustermann', 'Male', 1, 0, 'hash1', 'microsoft', 'microsoft@microsoft.com'),
             #(2, 2, 2, 2, 'Anna', 'Schmidt', 'Female', 1, 0, 'hash2', 'facebook', 'facebook@facebook.com'),
             #(3, 2, 2, 2, 'THM', 'GI', 'Female', 1, 0, 'hash3', 'google', 'google@google.com'),
             (4, 3, 3, 3, 'Max', 'Mustermann', 'Male', 1, 0, 'hash4', 'microsoft', 'microsoft@microsoft.com'),
             ]


from insert_user import insert_users

insert_users(user_data, db_path)
