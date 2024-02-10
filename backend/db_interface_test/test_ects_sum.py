# test script for ects_sum in db_interface
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

# Import function from db_interface
from ects_sum import get_ects_sum  

# Define module codes
module_code1 = 'CS1013' #6 ects
#module_code2 = 'CS1014' #6 ects
module_code2 = 'CS1025' #3 ects

# call function
total_ects = get_ects_sum(module_code1, module_code2, db_path)  # Verwende den importierten Funktionsnamen

# process result
if total_ects is not None:
    print(f"Gesamt-ECTS für {module_code1} und {module_code2}: {total_ects}")
else:
    print("Ein Fehler ist aufgetreten.")
