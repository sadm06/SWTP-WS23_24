import os
import backend.db_interface.check_module_studyPlan as checkModuleSP
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

internship_list = ['CS2021', 'CS2011', 'CS2023', 'CS2015', 'CS2012', 'II1006']

def internship_check(studyPlan_id):
    dic = {}
    dic['internship'] = 0
    dic['module_internship'] = ''

    for module in internship_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==1):
            dic['internship'] = 1
            dic['module_internship'] = module
            break
    if(dic['internship'] == 1):
        return const.INTERNSHIP_AVAILABLE, dic
    else:
        return const.INTERNSHIP_NOT_AVAILABLE, dic
                



