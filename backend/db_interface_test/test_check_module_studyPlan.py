import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from check_module_studyPlan import check_entry_in_studyplan_module

studyplan_id = '4'
module_code = 'CS2315'

# Aufruf der Funktion
result = check_entry_in_studyplan_module(studyplan_id, module_code, db_path)

# Verarbeiten des Ergebnisses
if result == 1:
    print("Die Kombination existiert in der Tabelle.")
elif result == 0:
    print("Die Kombination existiert nicht in der Tabelle.")
else:
    print("Es ist ein Fehler aufgetreten.")