import os
import backend.db_interface.print_studyPlan_module as spM
import backend.db_interface.get_module_name_by_code as getModName
import backend.db_interface.get_module_ects as getModCredit
import backend.db_interface.get_modul_ungraded_flag as getUngraded
import backend.logic.constants as const

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve all module information in a study plan and save it in a dictionary.
# Output: List of dictionaries containing module information, including modul_code, modul_name, ects, grade_point, grade_percentage, passed, is_ungraded.
def get_all_modules_studyPlan(study_plan_id):

    # get all information of modules in a study plan
    study_plan = spM.get_studyplan_module_by_id(study_plan_id, db_path)
    modic_list = []
    
    # Check if study plan information is not None.
    if(study_plan != None):
        k = 1
        # Check if there are modules in the study plan.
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
                # Check if the module is passed or not.
                if(obj[k]==0):
                    dic['passed'] = 'NBE'
                else:
                    dic['passed'] = 'BE'
                # Check if the module is ungraded.
                is_ungraded = getUngraded.get_ungraded_flag_by_module_code(dic['modul_code'], db_path)
                dic['is_ungraded'] = is_ungraded     
                # Append the dictionary to the list.
                modic_list.append(dic)
                k = 1
        return modic_list
    else:
        return const.DB_FETCH_ERROR # Return a constant indicating a database fetch error.