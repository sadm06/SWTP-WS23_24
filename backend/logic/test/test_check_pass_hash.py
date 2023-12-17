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

# add path of password module to sys-path
#module_path = os.path.abspath(os.path.join('..', '..', 'db_interface'))  
#sys.path.append(module_path)

from check_hash_UserPass import check_user_password

#Benutzereingaben, um sie an die Funktion zu übergeben
password = "99test99"
user_id = 3

# Aufruf der Funktion mit den Benutzereingaben
check_user_password(password, user_id,db_path)