# test script for deleting an entry in the studyplan_module table
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from del_entry_studyPlan_Module import delete_studyplan_module_entry

# studyplan_id and module_code to delete
studyplan_id_to_delete = 55
module_code_to_delete = "BI1017"

# call function
delete_success = delete_studyplan_module_entry(studyplan_id_to_delete, module_code_to_delete, db_path)

# print result
if delete_success:
    print("Eintrag erfolgreich gelöscht.")
else:
    print("Fehler beim Löschen des Eintrags.")