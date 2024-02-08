import  os
import backend.db_interface.get_actual_studyPlan_by_id as getAcPlan
import backend.db_interface.get_theoretical_studyPlan_by_id as getTPlan


# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))


# Function to retrieve information about a study plan.
# Input: user_id - ID of the user, theoretical_flag - Flag indicating whether the study plan is theoretical (1) or actual (0),
# ects - ECTS for the study plan.
# Output: Dictionary containing study plan information such as studyPlan_id, average_point, average_percentage, and ects.
def get_studyPlan_info(user_id, theoretical_flag, ects=0):
    # Initialize an empty dictionary to store study plan information.
    study_plan = {}
    
    # Check if the study plan is theoretical or actual and retrieve the study plan information accordingly.
    if(theoretical_flag == 0):
        studyPlan = getAcPlan.get_actual_studyplan_by_id(user_id, db_path)
    else:
        studyPlan = getTPlan.get_actual_studyplan_by_id(user_id, db_path)

    # Check if the study plan is None (not found) and set default values in the study_plan dictionary.
    if(studyPlan == None):
        study_plan['studyPlan_id'] =  None
        study_plan['average_point'] =  '-'
        study_plan['average_percentage'] =  '-'
        study_plan['ects'] = '-'
    else:
        # Populate the study_plan dictionary with the retrieved study plan information.
        study_plan['studyPlan_id'] =  studyPlan['studyPlan_id']
        study_plan['average_point'] =  studyPlan['average_point']
        study_plan['average_percentage'] =  studyPlan['average_percentage']
        study_plan['ects'] = ects
       
    # Return the study_plan dictionary.      
    return study_plan

