# test script to check the password hash function
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, os.pardir, 'db', 'Studytrackr.db'))
# actual sys-directory

# interface path
db_interface_path = os.path.abspath(os.path.join(basedir,os.pardir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from check_hash_UserPass import check_user_password

# sample test data
password = "test1"
user_id = 100

# call the function to check the password 
check_user_password(password, user_id,db_path)