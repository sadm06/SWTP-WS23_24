import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_all_moduleNames_ects import get_module_info

# Funktion aufrufen und Ergebnisse erhalten
module_info = get_module_info(db_path)

# Überprüfen und mit den Werten arbeiten
if module_info:
    for module_name, ects in module_info:
        print(f"{module_name} = {ects} ECTS")
else:
    print("Fehler beim Abrufen der Daten.")
