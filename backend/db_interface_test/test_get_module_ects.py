# test script to get ects by module_code
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)


from get_module_ects import get_ects

# sample module_code for testing
module_code = 'BI1017'

# call function to get ects by module_code
ects = get_ects(module_code, db_path)

# process result
if ects is not None:
        print(f"ECTS für Modul {module_code}: {ects}")
else:
        print(f"Kein Eintrag gefunden für Modul {module_code}")
