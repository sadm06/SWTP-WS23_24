# test script to print module information for a specific module by module code
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

# Import the function from module_info.py
from print_prof_module import get_module_info

# sample module code to find
module_code = 'CS1013'  

# call the function to find module information 
module_info = get_module_info(module_code, db_path)

# print module information
# error handling if sql query fails is handled in the function
for module_name, professors in module_info.items():
    print(f"Module Name: {module_name}")
    print(f"Professors: {', '.join(professors)}")
