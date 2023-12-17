import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

# Importiere die Funktion aus module_info.py
from print_prof_module import get_module_info

# Rufe die Funktion auf, um Informationen zu einem bestimmten Modulcode abzurufen
module_code = 'CS1013'  # Hier den gewünschten Modulcode angeben

module_info = get_module_info(module_code, db_path)

# Ausgabe der abgerufenen Informationen
for module_name, professors in module_info.items():
    print(f"Module Name: {module_name}")
    print(f"Professors: {', '.join(professors)}")
