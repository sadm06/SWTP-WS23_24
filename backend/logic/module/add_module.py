import os
import backend.db_interface.insert_studyPlan_module as addM
import backend.db_interface.get_module_code as gmC
import backend.db_interface.check_module_studyPlan as cmSP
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

<<<<<<< HEAD
def add_module_in_studyPlan(study_plan_id, module_name, grade_percentage=0, pass_flag = 1):
=======
<<<<<<< HEAD
def add_module_in_studyPlan(study_plan_id, module_name, grade_percentage, pass_flag):
=======
def add_module_in_studyPlan(study_plan_id, module_name, grade_percentage, pass_flag = 1):
>>>>>>> 1cf8603bde8e1dc610bc052c45e562910df3ec15
>>>>>>> 837af549eb39a0d89eb66223669113d17ae6bf69
    
    modul_code = gmC.get_module_code_by_name(module_name, db_path)

    if(cmSP.check_entry_in_studyplan_module(study_plan_id, modul_code, db_path) == 1):
        return const.SAME_MODULE_ERROR #-63
    
    check_result = cR.check_modul_req(study_plan_id, modul_code)
    if(type(check_result) is list):
        return const.REQUIRED_MODULES_NOT_AVAILABLE, check_result #-65
    
    # calculate point from percentage
    grade_point = calc.convert_point(grade_percentage)

<<<<<<< HEAD
=======
    # if grade is < 50, set pass_flag 0
    if(grade_percentage < 50):
        pass_flag = 0

>>>>>>> 1cf8603bde8e1dc610bc052c45e562910df3ec15
    # insert in StudyPlan Module
    if(addM.insert_into_studyplan_module(study_plan_id,modul_code,grade_point,grade_percentage,pass_flag,db_path) == False):
        return const.DB_INSERT_ERROR #-10
    
    return const.MODULE_ADD_SUCCESS #12

