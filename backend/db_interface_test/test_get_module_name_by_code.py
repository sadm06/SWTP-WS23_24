# test script to get module_name by module_code
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_module_name_by_code import retrieve_module_name

# sample module_code for testing
module_codes_to_search = ['BA1004']  # search for BA1004

# call function to get module_name by module_code
result = retrieve_module_name (module_codes_to_search, db_path)

# process result
if result:
    print(f"Gefunden: {result}")
else:
    print("Keine Übereinstimmung gefunden.")
