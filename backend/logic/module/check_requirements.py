import os
import backend.db_interface.get_module_name_by_code as moduleN
import backend.db_interface.get_required_modules as grM
import backend.db_interface.get_requirement_modules as getRequirement
import backend.db_interface.check_module_studyPlan as cmSP
import backend.logic.module.get_passed_flag as getPassed
import backend.logic.constants as const

# List of main semesters and a specific list of six modules.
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

# Function to check whether module requirements are fulfilled.
def check_modul_req(studyPlan_id, modul_code):
        
    required_modules = grM.get_module_requirements(modul_code, db_path)
    req_mod = []
    if(required_modules):
        for mod in required_modules:
            req_mod.append(mod[1])
    if(required_modules == None):
        return const.NO_REQUIRED_MODULE # No required modules for the input module.
    else:
        # Check if any module is required.
        not_available_modules = []
        if(req_mod != six_modules_list):
            for module in required_modules:
                if(cmSP.check_entry_in_studyplan_module(studyPlan_id, module[1], db_path) == 0 or \
                getPassed.get_passed_flag(studyPlan_id,module[1])==0):
                    not_available_modules.append(moduleN.retrieve_module_name([module[1]], db_path))
        if(len(not_available_modules)==0):
            return const.REQUIRED_MODULES_AVAILABLE # All required modules are available.
        else:
            return not_available_modules # Return a list of not available modules.


# Function to check module requirements backward.
def check_modul_req_backward(studyPlan_id,modul_code):

    requirement_modules = getRequirement.get_module_requirements(modul_code, db_path)

    # Remove main semesters from the requirement modules.
    for module in main_semesters_list:
        if(requirement_modules):
            if(module in requirement_modules):
                requirement_modules.remove(module)
    if(requirement_modules):
        for mod in requirement_modules:
            # Check if any requirement module is available in the study plan.
            if(cmSP.check_entry_in_studyplan_module(studyPlan_id, mod, db_path) == 1):
                return const.REQUIREMENT_MODULE_AVALIABLE # No requirement modules are available.
            else:
                return const.REQUIREMENT_MODULE_NOT_AVALIABLE # No requirement modules specified.




