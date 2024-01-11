import os
import backend.db_interface.print_studyPlan_module as spM
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def get_all_modules_studyPlan(study_plan_id):
    
    study_plan = spM.get_studyplan_module_by_id(study_plan_id, db_path)

    if(study_plan != None):
        k = 1
        modic_list = []

        for obj in study_plan:
            dic = {}
            dic['modul_code'] = obj[k]
            k += 1
            dic['grade_point'] = obj[k]
            k += 1
            dic['grade_percentage'] = obj[k]
            k += 1
            dic['passed_flag'] = obj[k]
            modic_list.append(dic)
            k = 1

        return modic_list
    else:
        return const.DB_FETCH_ERROR #-13