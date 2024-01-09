import os
import backend.db_interface.insert_StudyPlan as sp
import backend.logic.constants as const

# TODO: check if studyPlan hat, and save old one in history
#       how much theoretical/real studyPlan in history/in studyPlan
#       first create and then add module or all at the end
#       can directly new theoretical or real

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def create_study_plan(user_id, is_theoretical, average_percentage=0, average_point=0.0):
    plan_id = sp.insert_into_studyplan(user_id, is_theoretical,average_percentage,average_point, db_path)
    if(plan_id < 0):
        return const.DB_INSERT_ERROR
    else:
        return plan_id