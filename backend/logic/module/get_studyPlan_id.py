import os
import backend.db_interface.get_actual_studyPlan_by_id as getAcPlan
import backend.db_interface.get_theoretical_studyPlan_by_id as getTPlan

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def get_studyPlan_id(user_id, theoretical_flag):
    if(theoretical_flag == 0):
        studyPlan = getAcPlan.get_actual_studyplan_by_id(user_id, db_path)
    else:
        studyPlan = getTPlan.get_actual_studyplan_by_id(user_id, db_path)

    if(studyPlan):
        return studyPlan['studyPlan_id']
    else: 
        return None