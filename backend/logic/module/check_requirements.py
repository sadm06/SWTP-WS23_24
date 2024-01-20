import os
import backend.db_interface.get_module_name_by_code as moduleN
import backend.db_interface.get_required_modules as grM
import backend.db_interface.check_module_studyPlan as cmSP
import backend.db_interface.get_StudyPlan_Module_grade_percentage as getGrade
import backend.logic.constants as const


# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# TODO: reflexionsgespräch vor dem swt
#       andere voraussetzungen

# checks whether module requirements are fulfilled
def check_modul_req(study_plan_id, modul_code):
    
    # check if any module required for input module
    # if not return corresponding value
    required_modules = grM.get_module_requirements(modul_code, db_path)
    if(required_modules == None):
        return const.NO_REQUIRED_MODULE #-64
    else:
        # if any module is required
        not_available_modules = []
        for module in required_modules:
            if(cmSP.check_entry_in_studyplan_module(study_plan_id, module[1], db_path) == 0):
                not_available_modules.append(moduleN.retrieve_module_name([module[1]], db_path))
            else:
                if(getGrade.get_modul_grade_percentage(study_plan_id,module[1],db_path) < 50):
                    not_available_modules.append(moduleN.retrieve_module_name([module[1]], db_path))
        if(len(not_available_modules)==0):
            return const.REQUIRED_MODULES_AVAILABLE #65
        else:
            return not_available_modules 
      
            


