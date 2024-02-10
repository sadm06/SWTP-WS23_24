# test script to get actual or theoretical studyplan_id with user_id and is_theoretical_plan_flag
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_studyPlan_id_of_user_id import get_studyplan_by_userId_and_flag

# sample user_id and is_theoretical_plan_flag
user_id = 0 
is_theoretical_flag = 0  # 1 = actual plan, 0 = theoretical plan

# call function to get studyplan_id for user_id and is_theoretical_plan_flag
studyplan_id = get_studyplan_by_userId_and_flag(user_id, is_theoretical_flag, db_path)

# process result and print output
if studyplan_id is not None:
    print(f"Die aktuelle studyPlan_id für user_id {user_id} und is_theoretical_plan_flag {is_theoretical_flag} ist: {studyplan_id}")
else:
    print(f"Kein passender Eintrag gefunden.")
    