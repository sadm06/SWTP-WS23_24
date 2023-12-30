import os
import backend.db_interface.check_hash_UserPass as chash
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# with userinfo (password, username, email), check if the data in db correct or avaliable
# op_code 1 = pass_check
# op_code 2 = username_check
# op_code 3 = email_check
# TODO: @william
#       for that 2 db_interface modules
#       1) username_check
#       2) email_check
#       update function according to return of db_interface_functions

def check_user(userinfo,user_id,db_path,op):
    if(op == 1):
        if(chash.check_user_password(userinfo, user_id, db_path) == 1):
            return const.PASSWORD_MATCH
    elif(op == 2):
        if(check_username(userinfo) == 1):
            return const.USERNAME_MATCH
    elif(op == 3):
        if(check_email(userinfo) == 1):
            return const.EMAIL_MATCH