# test script to print studyplan module information by studyplan id
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_studyPlan_module import get_studyplan_module_by_id

# Example call for retrieving the StudyPlan_Module information
studyplan_id = 1 
studyplan_module_info = get_studyplan_module_by_id(studyplan_id, db_path)

# Print the StudyPlan_Module information or an error message if not found
if studyplan_module_info is not None:
    print(f"StudyPlan_Module Information for StudyPlan ID {studyplan_id}: {studyplan_module_info}")
else:
    print("Fehler beim Abrufen der StudyPlan_Module-Informationen oder StudyPlan nicht gefunden.")