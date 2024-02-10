# test script to delete all entries in studyplan_module test
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from del_all_entrys_studyPlan_module import delete_all_studyplan_module_entries

# studyplan_id to delete
studyplan_id_to_delete = 2
# call function
success = delete_all_studyplan_module_entries(studyplan_id_to_delete, db_path)

# Process result
if success:
    print(f"Einträge mit studyPlan_id {studyplan_id_to_delete} wurden erfolgreich gelöscht.")
else:
    print(f"Fehler beim Löschen der Einträge.")
