import os
import backend.db_interface.check_hash_UserPass as chash
import backend.logic.constants as const
import backend.db_interface.check_user_email as cemail
import backend.db_interface.check_username as cuname

# Get the current system directory
basedir = os.getcwd()

# Construct the absolute path to the SQLite database
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to check user information against the database.
# Args:
#    - userinfo (dict): Dictionary containing user information (password, username, email).
#    - op (int): Operation code to specify the type of check.
#      - 1: Password check
#      - 2: Username check
#      - 3: Email check
#    - user_id (int, optional): User identifier (default is -1).
# Returns:
#     - int: Result code indicating the outcome of the check.
#      - For password check: PASSWORD_MATCH or PASSWORD_NO_MATCH
#      - For username check: USERNAME_MATCH or USERNAME_NO_MATCH
#      - For email check: EMAIL_MATCH or EMAIL_NO_MATCH
def check_user(userinfo,op,user_id = -1):
    # Check if the provided password matches the one in the database
    if(op == 1):
        if(chash.check_user_password(userinfo, user_id, db_path) == 0):
            return const.PASSWORD_MATCH 
        else:
            return const.PASSWORD_NO_MATCH 
    elif(op == 2):
        # Check if the provided username is available in the user table
        if(cuname.check_username_in_user_table(userinfo,db_path) == 0):
            return const.USERNAME_MATCH 
        else:
            return const.USERNAME_NO_MATCH 
    elif(op == 3):
        # Check if the provided email is available in the user table
        if(cemail.check_email_in_user_table(userinfo,db_path) == 0):
            return const.EMAIL_MATCH 
        else: 
            return const.EMAIL_NO_MATCH 