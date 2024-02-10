# test script to get required modules for a given module
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_required_modules import get_module_requirements

# example module to get required modules for
module_code = 'CS1025'

# get required modules by calling get_module_requirements
result = get_module_requirements(module_code, db_path)

# process result if any is returned or print message if no result
if result:
    for requirement in result:
        print(f"Modulcode: {requirement[0]}, Benötigtes Modul: {requirement[1]}")
else:
    print(f"Keine Modulanforderungen für den Modulcode '{module_code}' gefunden.")