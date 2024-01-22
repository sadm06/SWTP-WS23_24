import os
import backend.db_interface.print_studyPlan_module as spM
import backend.db_interface.get_module_ects as getECTS
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))


def calculate_ects_sum_studyPlan(studyPlan_id):
    study_plan = spM.get_studyplan_module_by_id(studyPlan_id, db_path)
    if(study_plan != None):
        ects_list = []
        for obj in study_plan:
            ects = getECTS.get_ects(obj[1], db_path)
            ects_list.append(ects)
        sum_ects = sum(ects_list)
        return sum_ects
    else:
        return const.DB_FETCH_ERROR #-13
    
def calculate_ects_sum(studyPlan_id):
    study_plan = spM.get_studyplan_module_by_id(studyPlan_id, db_path)
    if(study_plan != None):
        ects_list = []
        for obj in study_plan:
            if(obj[4]==1):
                ects = getECTS.get_ects(obj[1], db_path)
                ects_list.append(ects)
        sum_ects = sum(ects_list)
        return sum_ects
    else:
        return const.DB_FETCH_ERROR #-13
