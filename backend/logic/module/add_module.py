import os
import backend.db_interface.insert_studyPlan_module as addM
import backend.db_interface.get_module_code as gmC
import backend.db_interface.check_module_studyPlan as cmSP
import backend.db_interface.get_modul_ungraded_flag as getUngraded
import backend.logic.calculation.calculation as calc
import backend.logic.module.check_internship as internshipCheck
import backend.logic.module.bachelor_work_check as bachelorCheck
import backend.logic.module.main_semester_check as mainSemesterCheck
import backend.logic.module.check_requirements as cR
import backend.logic.constants as const

bachelor_work = 'CS3006'
internship_list = ['CS2021', 'CS2011', 'CS2023', 'CS2015', 'CS2012', 'II1006']
main_semesters_list = ['CS2315','CS2320','CS2327','CS2330','CS2331','CS2333','CS2334','CS2335','CS2339','CS2345','CS2348','CS2349','CS2350','CS2352',\
                       'CS2353','CS2355','CS2356','CS2358','CS2359','CS2360','CS2361','CS2362','CS2363','CS2364','CS2365','CS2368','CS2369','CS2370',\
                       'CS2371','CS2372','CS2373','CS2374','CS2375','CS2376','CS2377','CS2378','CS2379','CS2380','CS2381','CS2382','CS2383','CS2384',\
                       'CS2385','CS2011','CS2012','CS2015','CS2016','CS2018','CS2019','CS2020','CS2021','CS2022','CS2023','II1006',\
                        'CS1022','CS1023','SK1007','BA1005','CS1025','CS3004','CS3005']
                       
six_modules_list = ['CS1013', 'CS1014', 'MN1007', 'CS1016', 'MN1009', 'CS1017']

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# TODO: für unbenotete module - add only erforderliche Info und check also/punkte 0, note leer/bestanden 1
#       semester info
#       

# add module in studyPlan
# get modul_code by module-name from frontend
# check module is in StudyPlan saved / if yes return SAME_MODULE_ERROR
# check if any required module / if yes return REQUIRED_MODULES_NOT_AVAILABLE and list of required modules
# ungraded and passed for Ungraded_modules

def add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded):

    if(getUngraded.get_ungraded_flag_by_module_code(module_code,db_path)==1 and passed_ungraded==0):
        pass_flag = 0

    if(getUngraded.get_ungraded_flag_by_module_code(module_code,db_path)==0 and grade_percentage < 50):
        pass_flag = 0

    if(addM.insert_into_studyplan_module(studyPlan_id,module_code,grade_point,grade_percentage,pass_flag,db_path) == False):
        return const.DB_INSERT_ERROR #-10
    else:
        return const.MODULE_ADD_SUCCESS #12    


def add_module_in_studyPlan(studyPlan_id, module_name, grade_percentage, grade_point, pass_flag = 1, passed_ungraded = 1):
       
    module_code = gmC.get_module_code_by_name(module_name, db_path)

    if(cmSP.check_entry_in_studyplan_module(studyPlan_id, module_code, db_path) == 1):
        return const.SAME_MODULE_ERROR #-63
    
    if(module_code in internship_list):
        value = internshipCheck.internship_check(studyPlan_id)
        if(value[0] == const.INTERNSHIP_AVAILABLE):
            return value
        else:
            value = mainSemesterCheck.main_semesters_check(studyPlan_id)
            if(value[0] == const.MAIN_SEMESTER_CHECK_NOT_OK):
                return value
            else:
                return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)
    elif(module_code == bachelor_work):
        value = bachelorCheck.bachelor_work_requirements_check(studyPlan_id)
        if(value[0] == const.BACHELOR_WORK_NOT_APPROVED):
            return value
        else:
            return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)
    else:
        if(module_code in main_semesters_list):
            value = mainSemesterCheck.main_semesters_check(studyPlan_id)
            if(value[0] == const.MAIN_SEMESTER_CHECK_NOT_OK):
                return value
            else: 
                check_result = cR.check_modul_req(studyPlan_id, module_code)
            if(type(check_result) is list):
                return const.REQUIRED_MODULES_NOT_AVAILABLE, check_result #-65
            else:
                return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)
        else:
            check_result = cR.check_modul_req(studyPlan_id, module_code)
            if(type(check_result) is list):
                return const.REQUIRED_MODULES_NOT_AVAILABLE, check_result #-65
            else:
                return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)

