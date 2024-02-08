import os
import backend.db_interface.get_all_moduleNames_ects as gMN
import backend.logic.information.study_plan_module as studyPlanModule

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve a list of all module names from the database.
# Output: List of module names.
def get_module_names():
    # Retrieve a list of module information from the database.
    module_list = gMN.get_module_info(db_path)

    # Initialize an empty list to store module names.
    modul_name_list = []

     # Iterate through each module in the list and append its name to the modul_name_list.
    for module in module_list:
        modul_name_list.append(module[0])

    # Return the list of module names.
    return modul_name_list


# Function to retrieve a list of module names not present in a given study plan.
# Input: studyPlan_id - ID of the study plan.
# Output: List of module names not present in the study plan.
def get_excepted_module_names(studyPlan_id):
    # Initialize an empty list to store module names.
    name_list = []
    
    # Retrieve all modules from the given study plan.
    studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan_id)

    # Retrieve a list of all module names from the database.
    module_name_list = get_module_names()
    
    # Iterate through each module in the study plan and append its name to the name_list.
    for module in studyPlan_module:
        name_list.append(module['modul_name'])
    
    # Remove module names present in the study plan from the overall module_name_list.
    for name in name_list:
        if name in module_name_list:
            module_name_list.remove(name)

    # Return the list of module names not present in the study plan.
    return module_name_list