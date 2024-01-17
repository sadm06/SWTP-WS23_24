import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_module_sws import get_sws

module_code_to_query = "9000001" #Reflexionsgespräch

# Rufe die Funktion auf, um den Wert der 'sws'-Spalte abzurufen
sws_value = get_sws(module_code_to_query, db_path)

# Überprüfe, ob ein Wert gefunden wurde
if sws_value is not None:
    print(f"SWS für das Modul '{module_code_to_query}' beträgt: {sws_value}")
else:
    print(f"Kein Wert gefunden für das Modul '{module_code_to_query}'.")