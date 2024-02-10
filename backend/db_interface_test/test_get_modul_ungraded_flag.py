# test script to get ungraded_flag by module_code
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_modul_ungraded_flag import get_ungraded_flag_by_module_code

# sample module_code for testing
module_code = 'CS1025' #Hauptseminar

# call function to get ungraded_flag by module_code 
ungraded_flag = get_ungraded_flag_by_module_code(module_code, db_path)

# process result
if ungraded_flag is not None:
    print(f"Ungraded Flag für Modul {module_code}: {ungraded_flag}")
else:
    print(f"Kein Eintrag gefunden für Modul {module_code} oder Fehler beim Abrufen des ungraded_flag-Werts.")
