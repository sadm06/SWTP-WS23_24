
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)


from check_user_mail import check_email_in_user_table

# E-Mail-Adresse, die zu überprüfende E-Mail-Adresse
email_to_check = 'microssoft@microsoft.com'

# Aufruf der Funktion
email_exists = check_email_in_user_table(email_to_check, db_path)

