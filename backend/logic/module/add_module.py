import os
import backend.db_interface.insert_studyPlan_module as addM
import backend.db_interface.get_module_code as gmC
import backend.db_interface.check_module_studyPlan as cmSP
import backend.db_interface.get_modul_ungraded_flag as getUngraded
import backend.logic.calculation.calculation as calc
import backend.logic.module.check_requirements as cR
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# TODO: für unbenotete module - add only erforderliche Info und check also/punkte 0, note leer/bestanden 1
#       semester info
#       

# add module in studyPlan
# get modul_code by module-name from frontend
# check module is in StudyPlan saved / if yes return SAME_MODULE_ERROR
# check if any required module / if yes return REQUIRED_MODULES_NOT_AVAILABLE and list of required modules
# ungraded and passed for Ungraded_modules


def add_module_in_studyPlan(study_plan_id, module_name, grade_percentage, grade_point, pass_flag = 1, passed_ungraded = 1):
       
    modul_code = gmC.get_module_code_by_name(module_name, db_path)

    if(cmSP.check_entry_in_studyplan_module(study_plan_id, modul_code, db_path) == 1):
        return const.SAME_MODULE_ERROR #-63
    
    check_result = cR.check_modul_req(study_plan_id, modul_code)
    
    if(type(check_result) is list):
        return const.REQUIRED_MODULES_NOT_AVAILABLE, check_result #-65
    
    # calculate point from percentage
    #grade_point = calc.convert_point(grade_percentage)

    # if grade is < 50, set pass_flag 0
    if(getUngraded.get_ungraded_flag_by_module_code(modul_code,db_path)==1 and passed_ungraded==0):
        pass_flag = 0

    if(getUngraded.get_ungraded_flag_by_module_code(modul_code,db_path)==0 and grade_percentage < 50):
        pass_flag = 0

    # insert in StudyPlan Module
    if(addM.insert_into_studyplan_module(study_plan_id,modul_code,grade_point,grade_percentage,pass_flag,db_path) == False):
        return const.DB_INSERT_ERROR #-10
    
    return const.MODULE_ADD_SUCCESS #12

