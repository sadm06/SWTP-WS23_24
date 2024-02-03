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

# Define constants and lists for bachelor work, internship, main semesters, and six modules.
bachelor_work = 'CS3006'
internship_list = ['CS2021', 'CS2011', 'CS2023', 'CS2015', 'CS2012', 'II1006']
main_semesters_list = ['CS2315','CS2320','CS2327','CS2330','CS2331','CS2333','CS2334','CS2335','CS2339','CS2345','CS2348','CS2349','CS2350','CS2352',\
                       'CS2353','CS2355','CS2356','CS2358','CS2359','CS2360','CS2361','CS2362','CS2363','CS2364','CS2365','CS2368','CS2369','CS2370',\
                       'CS2371','CS2372','CS2373','CS2374','CS2375','CS2376','CS2377','CS2378','CS2379','CS2380','CS2381','CS2382','CS2383','CS2384',\
                       'CS2385','CS2011','CS2012','CS2015','CS2016','CS2018','CS2019','CS2020','CS2021','CS2022','CS2023','II1006',\
                        'CS1022','CS1023','SK1007','BA1005','CS1025','CS3004','CS3005']
                       
six_modules_list = ['CS1013', 'CS1014', 'MN1007', 'CS1016', 'MN1009', 'CS1017']

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to add a module to a study plan after various checks.
# Output: Constants indicating success or specific error codes.
def add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded):
    
    # Check for ungraded modules and adjust pass flag accordingly.
    if(getUngraded.get_ungraded_flag_by_module_code(module_code,db_path)==1 and passed_ungraded==0):
        pass_flag = 0

    # If module is not ungraded and grade percentage is less than 50, set pass flag to 0.
    if(getUngraded.get_ungraded_flag_by_module_code(module_code,db_path)==0 and grade_percentage < 50):
        pass_flag = 0

    # Insert the module into the study plan.
    if(addM.insert_into_studyplan_module(studyPlan_id,module_code,grade_point,grade_percentage,pass_flag,db_path) == False):
        return const.DB_INSERT_ERROR #-10
    else:
        return const.MODULE_ADD_SUCCESS #12    

# Function to add a module to a study plan with additional checks.
# Output: Constants indicating success or specific error codes.
def add_module_in_studyPlan(studyPlan_id, module_name, grade_percentage, grade_point, pass_flag = 1, passed_ungraded = 1):
       
    # Get the module code by module name.   
    module_code = gmC.get_module_code_by_name(module_name, db_path)

    # Check if the module is already in the study plan.
    if(cmSP.check_entry_in_studyplan_module(studyPlan_id, module_code, db_path) == 1):
        return const.SAME_MODULE_ERROR # Module already in the study plan.
    
    # Check if the module is an internship.
    if(module_code in internship_list):
        value = internshipCheck.internship_check(studyPlan_id)
        if(value[0] == const.INTERNSHIP_AVAILABLE):
            return value
        else:
            # Check main semesters if internship not available.
            value = mainSemesterCheck.main_semesters_check(studyPlan_id)
            if(value[0] == const.MAIN_SEMESTER_CHECK_NOT_OK):
                return value
            else:
                return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)
    # Check if the module is a bachelor work.
    elif(module_code == bachelor_work):
        value = bachelorCheck.bachelor_work_requirements_check(studyPlan_id)
        if(value[0] == const.BACHELOR_WORK_NOT_APPROVED):
            return value
        else:
            return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)
    else:
        # Check main semesters and module requirements for other cases.
        if(module_code in main_semesters_list):
            value = mainSemesterCheck.main_semesters_check(studyPlan_id)
            if(value[0] == const.MAIN_SEMESTER_CHECK_NOT_OK):
                return value
            else: 
                # Check module requirements.
                check_result = cR.check_modul_req(studyPlan_id, module_code)
            if(type(check_result) is list):
                return const.REQUIRED_MODULES_NOT_AVAILABLE, check_result #-65
            else:
                return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)
        else:
            # Check module requirements for other cases.
            check_result = cR.check_modul_req(studyPlan_id, module_code)
            if(type(check_result) is list):
                return const.REQUIRED_MODULES_NOT_AVAILABLE, check_result #-65
            else:
                return add_module_after_check(studyPlan_id, module_code, grade_percentage, grade_point, pass_flag, passed_ungraded)

