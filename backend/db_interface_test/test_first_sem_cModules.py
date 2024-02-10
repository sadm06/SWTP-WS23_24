# test script for first semester Compulsory modules
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_sem_Cmodule import retrieve_module_names

# Compulsory modules with six prerequisite modules for first semester
module_codes = ['CS1013', 'MN1008', 'CS1014', 'MN1007', 'CS1028']  # Sem 1 Pflichtmodule
modules_info = retrieve_module_names(module_codes, db_path)

# processing results
for code, names in modules_info.items():
    #print(f"Module names for code '{code}':")
    if names:
        for name in names:
            print(name)
    else:
        print("No module found for this code.")
