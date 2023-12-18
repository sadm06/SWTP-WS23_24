import sys, os

SUCCESS = 0
ERROR = -1

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# interface path
db_interface_path = os.path.abspath(os.path.join(basedir,os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

#Password_Functions Directory
password_path = os.path.abspath(os.path.join(basedir, 'password'))

sys.path.append(db_interface_path)
sys.path.append(password_path)

from insert_user import insert_users
from get_user_id import get_user_id_by_first_name
from insert_User_pass import insert_user_password
from pass_hash import hash_password


# TODO: from @william
#       user_id, studyPlan_id, module, pass_hash
#       success_code from functions
#       insert_user return user_id
#       user_id automatic
#       from @jane
#       bacholar_flag, master_flag

def create_account(user_data):

    first_name = user_data['name']
    last_name = user_data['vorname']
    gender = user_data['gender']
    study_course = user_data['studiengang']
    username = user_data['username']
    password = user_data['password']
    email = user_data['email']

    hashed_pass = hash_password(password)
    
    user_info = list(user_id,studyPlan_id,study_course,module,last_name,first_name,gender,bachelor_flag,master_flag,hashed_pass,username,email)

    insert_users(user_info, db_path)
    
    user_id = get_user_id_by_first_name(first_name, db_path)

    insert_user_password(hashed_pass, user_id, 1, db_path)

    return SUCCESS




