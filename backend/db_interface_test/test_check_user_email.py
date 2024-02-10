# test script check if email is in user table
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)


from check_user_email import check_email_in_user_table

# email to check
email_to_check = 'google@google.com'

# call function
email_exists = check_email_in_user_table(email_to_check, db_path)

