import os
import backend.db_interface.get_module_ects as getECTS
import backend.db_interface.check_module_studyPlan as cmSP
import backend.db_interface.del_entry_studyPlan_Module as deleteNote
import backend.logic.module.bachelor_work_check as bachelorCheck
import backend.logic.module.main_semester_check as mainSemesterCheck
import backend.logic.module.check_requirements as checkRequirements
import backend.db_interface.insert_studyPlan_module as updateNote

import backend.logic.constants as const

# List of modules and semesters
six_modules_list = ['CS1013', 'CS1014', 'MN1007', 'CS1016', 'MN1009', 'CS1017']
main_semesters_list = ['CS2315','CS2320','CS2327','CS2330','CS2331','CS2333','CS2334','CS2335','CS2339','CS2345','CS2348','CS2349','CS2350','CS2352',\
                       'CS2353','CS2355','CS2356','CS2358','CS2359','CS2360','CS2361','CS2362','CS2363','CS2364','CS2365','CS2368','CS2369','CS2370',\
                       'CS2371','CS2372','CS2373','CS2374','CS2375','CS2376','CS2377','CS2378','CS2379','CS2380','CS2381','CS2382','CS2383','CS2384',\
                       'CS2385','CS2011','CS2012','CS2015','CS2016','CS2018','CS2019','CS2020','CS2021','CS2022','CS2023','II1006',\
                        'CS1022','CS1023','SK1007','BA1005','CS1025','CS3004','CS3005']

# Actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to update a module in a study plan.
def update_module(studyPlan_id, module_code,grade_point,grade_percentage,passed_flag):
    # Check if the module is not passed.
    if(passed_flag==0):
        if(bachelorCheck.bachelor_work_backward_check(studyPlan_id) == const.BACHELOR_WORK_AVAILABLE):
            return const.BACHELOR_WORK_AVAILABLE # Bachelor work is available, cannot update.

        # Check for main semester danger.
        for module in main_semesters_list:
            if(cmSP.check_entry_in_studyplan_module(studyPlan_id,module,db_path)==1):
                if(mainSemesterCheck.main_semesters_backward_check(studyPlan_id,module_code,getECTS.get_ects(module_code,db_path))==const.MAIN_SEMESTER_DANGER):
                    return const.MAIN_SEMESTER_DANGER # Module in a main semester and updating is dangerous.

        # Check for requirement module availability.    
        if(checkRequirements.check_modul_req_backward(studyPlan_id,module_code)==const.REQUIREMENT_MODULE_AVALIABLE):
            return const.REQUIREMENT_MODULE_AVALIABLE # Requirement module is still required, cannot update.
        
        # Attempt to update the module entry.
        if(updateNote.insert_into_studyplan_module(studyPlan_id,module_code,grade_point,grade_percentage,passed_flag,db_path)):
            return True # Update successful.
        else:
            return False  # Update failed.
    else:
        # If the module is passed, update it directly.
        if(updateNote.insert_into_studyplan_module(studyPlan_id,module_code,grade_point,grade_percentage,passed_flag,db_path)):
            return True # Update successful.
        else:
            return False  # Update failed.