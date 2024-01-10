import os
import backend.logic.calculation.calculation as calc

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# TODO: get_modul_code(modul_name)
# date in studyPlanModule - from user?

def add_module_in_studyPlan(study_plan_id, module_name, grade_percentage):

    '''
    modul_code = get_modul_code(module_name)

    if(check_modul_is_saved(study_plan_id, modul_code) == 1):
        return SAME_MODULE_ERROR
    
    if(check_modul_req(study_plan_id, modul_code) == 0):
        return MODULE_REQUIREMENT_ERROR
    
    grade_point = calc.convert_point(grade_percentage)

    if(insert_into_study_plan_module(study_plan_id,modul_code,grade_point,grade_percentage,db_path) == 0):
        return DB_INSERT_ERROR
    
    return MODULE_ADD_SUCCESS
    '''

