# test script to get the actual studyPlan for a user
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_actual_studyPlan_by_id import get_actual_studyplan_by_id

# Example value for the studyPlan_id
user_id = 14777

# Call the function and output the entry with the highest studyPlan_id for the specified user_id and is_theoretical_plan_flag = 0
highest_studyplan = get_actual_studyplan_by_id(user_id, db_path)

# process the result
if highest_studyplan is not None:
    print(f"Highest StudyPlan for user_id {user_id} with is_theoretical_plan_flag = 0:")
    print(highest_studyplan)
else:
    print(f"Fehler beim Abrufen des höchsten StudyPlans für user_id {user_id} oder kein StudyPlan gefunden.")