import os
import backend.db_interface.print_studyPlan_module as spM
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def get_passed_flag(studyPlan_id, module_code):
    study_plan = spM.get_studyplan_module_by_id(studyPlan_id, db_path)
    for obj in study_plan:
        if(obj[1] == module_code):
            return obj[4]
    
    return const.NO_MODULE_IN_PLAN #-66
        


