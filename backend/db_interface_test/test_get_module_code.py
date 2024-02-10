# test script to get module_code by module_name
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_module_code import get_module_code_by_name

# sample module_name for testing
module_name = 'Algorithmen und Datenstrukturen' #CS1017

# call function to get module_code by module_name
module_code = get_module_code_by_name(module_name, db_path)

# process result
if module_code:
    print(f"Der module_code für '{module_name}' ist: {module_code}")
else:
    print(f"Der module_name '{module_name}' wurde nicht gefunden.")