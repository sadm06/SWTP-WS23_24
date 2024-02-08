import os
import backend.db_interface.print_studyPlan_module as spM
import backend.logic.constants as const

# Get the current system directory
basedir = os.getcwd()

# Construct the absolute path to the SQLite database
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve the 'passed' flag for a specific module in a study plan.
# Args:
#    - studyPlan_id (int): Identifier for the study plan.
#    - module_code (str): Code of the module for which the 'passed' flag is to be retrieved.
# Returns:
#    - int: The 'passed' flag for the specified module in the study plan. If the module is not found, returns const.NO_MODULE_IN_PLAN.
def get_passed_flag(studyPlan_id, module_code):
    
    # Get the study plan modules for the specified study plan and database path
    study_plan = spM.get_studyplan_module_by_id(studyPlan_id, db_path)
    # Iterate through the study plan modules to find the specified module_code
    for obj in study_plan:
        if(obj[1] == module_code):
            return obj[4]  # Return the 'passed' flag if the module is found
        
    # Return a constant indicating that the module is not in the study plan
    return const.NO_MODULE_IN_PLAN 
        


