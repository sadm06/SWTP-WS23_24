import os
import backend.db_interface.check_hash_UserPass as chash
import backend.logic.constants as const
import backend.db_interface.check_user_email as cemail
import backend.db_interface.check_username as cuname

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

def check_user(userinfo,op,user_id = -1):
    if(op == 1):
        if(chash.check_user_password(userinfo, user_id, db_path) == 0):
            return const.PASSWORD_MATCH #60
        else:
            return const.PASSWORD_NO_MATCH #-60
    elif(op == 2):
        if(cuname.check_username_in_user_table(userinfo,db_path) == 0):
            return const.USERNAME_MATCH #61
        else:
            return const.USERNAME_NO_MATCH #-61
    elif(op == 3):
        if(cemail.check_email_in_user_table(userinfo,db_path) == 0):
            return const.EMAIL_MATCH #62
        else: 
            return const.EMAIL_NO_MATCH #-62