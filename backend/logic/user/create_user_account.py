import os
import backend.db_interface.insert_user as iu
import backend.db_interface.insert_User_pass as iup
import backend.logic.password.pass_hash as ph
import backend.db_interface.get_user_id as guid
import backend.db_interface.get_courseofstudy_id as gcid
import backend.logic.user.check_user as cuser

import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# the data, that is submitted from register form, is inserted in db with db_interface modules 

# TODO: from @william
#       user_id, studyPlan_id, module??, pass_hash
#       success_code from functions
#       insert_user return user_id
#       user_id automatic
#       from @jane
#       bacholar_flag, master_flag

def create_account(user_data):

    if(cuser.check_user(user_data['email'],3) == const.EMAIL_MATCH \
       and cuser.check_user(user_data['username'],2) == const.USERNAME_MATCH):
        return const.USER_EXIST
    else:
        # these are to test function, they will be updated in db // tables will be updated by @william
        user_id = 10000
        study_plan_id = 100
        module = 444

        bachelor = 1
        master = 0
        if(user_data['diploma'] == 'master'):
            master = 1
            bachelor = 0
    
        user_info = [(user_id,study_plan_id,gcid.get_course_id_by_name(user_data['studiengang'], db_path), \
                    module,user_data['name'],user_data['vorname'],user_data['gender'], \
                        bachelor,master,ph.hash_password(user_data['password']), \
                            user_data['username'],user_data['email'])]
        if(iu.insert_users(user_info, db_path) != 0):
            return const.DB_INSERT_ERROR
    
        user_id = guid.get_user_id_by_first_name(user_data['username'], db_path)
        if(user_id == None):
            return const.NO_USER
        
        if(iup.insert_user_password(ph.hash_password(user_data['password']), user_id, 1, db_path) != 0):
            return const.DB_INSERT_ERROR
        
        return const.ACCOUNT_CREATE_SUCCESS

