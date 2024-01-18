import  os
import backend.db_interface.get_average_percentage_studyPlan as getAvPercent
import backend.db_interface.get_studyPlan_average_point as getAvPoint
import backend.db_interface.get_actual_studyPlan_by_id as getAcPlan
import backend.db_interface.get_theoretical_studyPlan_by_id as getTPlan
import backend.logic.information.study_plan_module as studyPlanM
import backend.logic.calculation.ects_calculate as calcECTS


# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def get_studyPlan_info(user_id, theoretical_flag=0):
    
    study_plan = {}
    
    if(theoretical_flag == 0):
        studyPlan = getAcPlan.get_actual_studyplan_by_id(user_id, db_path)
    else:
        studyPlan = getTPlan.get_actual_studyplan_by_id(user_id, db_path)

    if(studyPlan == None):
        study_plan['average_point'] =  '-'
        study_plan['average_percentage'] =  '-'
        study_plan['ects'] = '-'
    else:
        studyPlan_module = studyPlanM.get_all_modules_studyPlan(studyPlan['studyPlan_id'])
        study_plan['studyPlan_id'] =  studyPlan['studyPlan_id']
        study_plan['average_point'] =  studyPlan['average_point']
        study_plan['average_percentage'] =  studyPlan['average_percentage']
        if(len(studyPlan_module)==0):
            study_plan['ects'] = 0
        else:
            study_plan['ects'] = calcECTS.calculate_ects_sum_studyPlan(studyPlan['studyPlan_id'])
        
    return study_plan

