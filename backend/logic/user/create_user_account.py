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

def create_account(user_data, role):

    if(cuser.check_user(user_data['email'],3) == const.EMAIL_MATCH \
       or cuser.check_user(user_data['username'],2) == const.USERNAME_MATCH):
        return const.USER_EXIST
    else:
        role_id = 0
        if(role == 'user'):
            #role_id = get_role_id(is_user == 1 and is_admin == 0 and is_guest == 0)
            pass
        elif(role == 'admin'):
            #role_id = get_role_id(is_user == 0 and is_admin == 1 and is_guest == 0)
            pass
        elif(role== 'guest'):
            #role_id = get_role_id(is_user == 0 and is_admin == 0 and is_guest == 1)
            pass
        elif(role == 'useradmin'):
            #role_id = get_role_id(is_user == 1 and is_admin == 1 and is_guest == 0)
            pass
        course_of_study_id = gcid.get_course_id_by_name(user_data['studiengang'], db_path)
        hashed_pass = ph.hash_password(user_data['password'])
        bachelor_flag = 1
        #is_bachelor(course_of_study_id)
        user_info = [(course_of_study_id, user_data['name'], user_data['vorname'], \
                      user_data['gender'], hashed_pass, bachelor_flag, \
                            user_data['username'],user_data['email'], role_id)]
        if(iu.insert_users(user_info, db_path) != 0):
            return const.DB_INSERT_ERROR
    
        user_id = guid.get_user_id_by_first_name(user_data['username'], db_path)
        if(user_id == None):
            return const.NO_USER
        
        if(iup.insert_user_password(hashed_pass, user_id, 0, db_path) != 0):
            return const.DB_INSERT_ERROR
        
        return const.ACCOUNT_CREATE_SUCCESS

