import os
import backend.db_interface.check_module_studyPlan as checkModuleSP
import backend.db_interface.get_module_name_by_code as getModulName
import backend.logic.calculation.ects_calculate as calcECTS
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

six_modules_list = ['CS1013', 'CS1014', 'MN1007', 'CS1016', 'MN1009', 'CS1017']
main_semesters_list = ['CS2315','CS2320','CS2327','CS2330','CS2331','CS2333','CS2334','CS2335','CS2339','CS2345','CS2348','CS2349','CS2350','CS2352',\
                       'CS2353','CS2355','CS2356','CS2358','CS2359','CS2360','CS2361','CS2362','CS2363','CS2364','CS2365','CS2368','CS2369','CS2370',\
                       'CS2371','CS2372','CS2373','CS2374','CS2375','CS2376','CS2377','CS2378','CS2379','CS2380','CS2381','CS2382','CS2383','CS2384',\
                       'CS2385','CS2011','CS2012','CS2015','CS2016','CS2018','CS2019','CS2020','CS2021','CS2022','CS2023','II1006',\
                        'CS1022','CS1023','SK1007','BA1005','CS1025','CS3004','CS3005']

def main_semesters_check(studyPlan_id):
    dic = {}
    ects_sum = 0
    number_of_modules = 0
    
    for module in six_modules_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==1):
            number_of_modules += 1

    #ects_sum = calcECTS.calculate_ects_sum_studyPlan(studyPlan_id)
    ects_sum = calcECTS.calculate_ects_sum(studyPlan_id)

    dic['number_of_modules'] = number_of_modules
    dic['ects_sum'] = ects_sum
    six_mod = []
    for mod in six_modules_list:
        six_mod.append(getModulName.retrieve_module_name([mod], db_path))
    dic['six_modules'] = six_mod

    if(number_of_modules < 4 or ects_sum < 60):
        return const.MAIN_SEMESTER_CHECK_NOT_OK, dic
    else:
        return const.MAIN_SEMESTER_CHECK_OK, dic
    
def main_semesters_backward_check(studyPlan_id, module_code, ects):
    
    number_of_modules = 0
    
    if(module_code in six_modules_list):
        for module in six_modules_list:
            if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==1):
                number_of_modules += 1
    
    ects_sum = calcECTS.calculate_ects_sum(studyPlan_id)-ects

    if(number_of_modules == 4 or ects_sum < 60):
        return const.MAIN_SEMESTER_DANGER
    else:
        return const.MAIN_SEMESTER_OK