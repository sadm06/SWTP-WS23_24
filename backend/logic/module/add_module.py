import os
import backend.db_interface.insert_studyPlan_module as addM
import backend.logic.calculation.calculation as calc
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# TODO: get_modul_code(modul_name)
# date in studyPlanModule - from user?

def add_module_in_studyPlan(study_plan_id, module_name, grade_percentage, pass_flag):
    # place holder, will be updated
    grade_point = 0
    modul_code = "CS2015"
    '''
    modul_code = get_modul_code(module_name)

    if(check_modul_is_saved(study_plan_id, modul_code) == 1):
        return SAME_MODULE_ERROR
    
    if(check_modul_req(study_plan_id, modul_code) == 0):
        return MODULE_REQUIREMENT_ERROR
    
    grade_point = calc.convert_point(grade_percentage)

    '''

    if(addM.insert_into_study_plan_module(study_plan_id,modul_code,grade_point,grade_percentage,pass_flag,db_path) == False):
        return const.DB_INSERT_ERROR #-10
    
    return const.MODULE_ADD_SUCCESS #12

