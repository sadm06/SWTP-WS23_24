import os
import backend.db_interface.get_all_moduleNames_ects as gMN
import backend.logic.information.study_plan_module as studyPlanModule

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))


def get_module_names():
    module_list = gMN.get_module_info(db_path)
    modul_name_list = []
    for module in module_list:
        modul_name_list.append(module[0])
    return modul_name_list


def get_excepted_module_names(studyPlan_id):
    name_list = []
    
    studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan_id)
    module_name_list = get_module_names()
    
    for module in studyPlan_module:
        name_list.append(module['modul_name'])
    
    for name in name_list:
        if name in module_name_list:
            module_name_list.remove(name)

    return module_name_list