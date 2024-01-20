import os
import backend.db_interface.print_studyPlan_module as spM
import backend.db_interface.get_module_name_by_code as getModName
import backend.db_interface.get_module_ects as getModCredit
import backend.db_interface.get_modul_ungraded_flag as getUngraded
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# get all module information in study plan and save in dictionary
# modul_code
# grade_point
# grade_percentage
# passed_flag

def get_all_modules_studyPlan(study_plan_id):

    # get all information of modules in a study plan
    study_plan = spM.get_studyplan_module_by_id(study_plan_id, db_path)
    modic_list = []
    
    if(study_plan != None):
        k = 1
        if(len(study_plan) != 0):
            for obj in study_plan:
                dic = {}
                dic['modul_code'] = obj[k]
                dic['modul_name'] = getModName.retrieve_module_name([dic['modul_code']], db_path)
                dic['ects'] = getModCredit.get_ects(dic['modul_code'], db_path)
                k += 1
                dic['grade_point'] = obj[k]
                k += 1
                dic['grade_percentage'] = obj[k]
                k += 1
                if(obj[k]==0):
                    dic['passed'] = 'NBE'
                else:
                    dic['passed'] = 'BE'
                is_ungraded = getUngraded.get_ungraded_flag_by_module_code(dic['modul_code'], db_path)
                dic['is_ungraded'] = is_ungraded     
                modic_list.append(dic)
                k = 1
        return modic_list
    else:
        return const.DB_FETCH_ERROR #-13