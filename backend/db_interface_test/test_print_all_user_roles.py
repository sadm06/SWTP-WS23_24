# test script to print all user roles
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_all_user_roles import get_user_roles

# call the function to find all user roles and print them or print an error message
# function atumatically prints all user roles
get_user_roles(db_path)
