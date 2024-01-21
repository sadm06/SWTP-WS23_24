import os
import backend.db_interface.check_module_studyPlan as checkModuleSP
import backend.logic.calculation.ects_calculate as calcECTS
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

six_modules_list = ['CS1013', 'CS1014', 'MN1007', 'CS1016', 'MN1009', 'CS1017']

def main_semesters_check(studyPlan_id):
    dic = {}
    ects_sum = 0
    number_of_modules = 0
    
    for module in six_modules_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==1):
            number_of_modules += 1

    ects_sum = calcECTS.calculate_ects_sum_studyPlan(studyPlan_id)

    dic['number_of_modules'] = number_of_modules
    dic['ects_sum'] = ects_sum
    dic['six_modules'] = six_modules_list

    if(number_of_modules < 4 or ects_sum < 60):
        return const.MAIN_SEMESTER_CHECK_NOT_OK, dic
    else:
        return const.MAIN_SEMESTER_CHECK_OK, dic