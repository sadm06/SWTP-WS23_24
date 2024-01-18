import  os
import backend.db_interface.get_actual_studyPlan_by_id as getAcPlan
import backend.db_interface.get_theoretical_studyPlan_by_id as getTPlan


# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def get_studyPlan_info(user_id, theoretical_flag, ects=0):
    
    study_plan = {}
    
    if(theoretical_flag == 0):
        studyPlan = getAcPlan.get_actual_studyplan_by_id(user_id, db_path)
    else:
        studyPlan = getTPlan.get_actual_studyplan_by_id(user_id, db_path)

    if(studyPlan == None):
        study_plan['studyPlan_id'] =  None
        study_plan['average_point'] =  '-'
        study_plan['average_percentage'] =  '-'
        study_plan['ects'] = '-'
    else:
        study_plan['studyPlan_id'] =  studyPlan['studyPlan_id']
        study_plan['average_point'] =  studyPlan['average_point']
        study_plan['average_percentage'] =  studyPlan['average_percentage']
        study_plan['ects'] = ects
        
    return study_plan

