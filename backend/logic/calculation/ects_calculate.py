import os
import backend.db_interface.print_studyPlan_module as spM
import backend.db_interface.get_module_ects as getECTS
import backend.logic.constants as const

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to calculate the total ECTS sum for all modules in a given study plan.
# Input: studyPlan_id - identifier for the study plan.
# Output: Total ECTS sum for all modules in the study plan.

def calculate_ects_sum_studyPlan(studyPlan_id):
    # Fetch the modules from the study plan.
    study_plan = spM.get_studyplan_module_by_id(studyPlan_id, db_path)
    
    if(study_plan != None):
        # Initialize a list to store the ECTS values for each module.
        ects_list = []

        # Iterate through each module in the study plan.
        for obj in study_plan:
            ects = getECTS.get_ects(obj[1], db_path)
            ects_list.append(ects)

        # Calculate the total ECTS sum.
        sum_ects = sum(ects_list)
        return sum_ects
    else:
        return const.DB_FETCH_ERROR 

# Function to calculate the total ECTS sum for modules marked as passed in a given study plan.
# Input: studyPlan_id - identifier for the study plan.
# Output: Total ECTS sum for required modules in the study plan.
    
def calculate_ects_sum(studyPlan_id):
    # Fetch the modules from the study plan.
    study_plan = spM.get_studyplan_module_by_id(studyPlan_id, db_path)

    if(study_plan != None):
        # Initialize a list to store the ECTS values for passed modules.
        ects_list = []

        # Check if the module is marked as passed.
        for obj in study_plan:
            if(obj[4]==1):
                # Get the ECTS value for the module and add it to the list.
                ects = getECTS.get_ects(obj[1], db_path)
                ects_list.append(ects)
        # Calculate the total ECTS sum for passed modules.
        sum_ects = sum(ects_list)
        return sum_ects
    else:
        return const.DB_FETCH_ERROR 
