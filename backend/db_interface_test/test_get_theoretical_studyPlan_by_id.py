# test script to retrieve theoretical studyplan by id
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_theoretical_studyPlan_by_id import get_actual_studyplan_by_id

# sample input
user_id = 14777 # ID of user with is_theoretical_plan_flag = 0

# call function to retrieve theoretical studyplan by id
studyplan = get_actual_studyplan_by_id(user_id, db_path)

# process output 
if studyplan is not None:
    print(f"Theoretischer StudyPlan für die user_id {user_id} mit is_theoretical_plan_flag = 0:")
    print(studyplan)
else:
    print(f"Fehler beim Abrufen des StudyPlans für user_id {user_id} oder kein StudyPlan gefunden.")