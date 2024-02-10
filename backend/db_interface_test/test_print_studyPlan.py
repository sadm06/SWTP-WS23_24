# test script to retrieve studyplan information by studyplan id
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_studyPlan import get_studyplan_by_id

# retrieve information for studyplan with id 5
studyplan_id = 5 

# call get_studyplan_by_id function to retrieve information
studyplan_info = get_studyplan_by_id(studyplan_id, db_path)

# print information or error message
if studyplan_info is not None:
    print(f"StudyPlan Information for StudyPlan ID {studyplan_id}: {studyplan_info}")
else:
    print("Fehler beim Abrufen der Studienplan-Informationen oder Studienplan nicht gefunden.")
