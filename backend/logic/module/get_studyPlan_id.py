import os
import backend.db_interface.get_actual_studyPlan_by_id as getAcPlan
import backend.db_interface.get_theoretical_studyPlan_by_id as getTPlan

# Get the current system directory

basedir = os.getcwd()

# Construct the absolute path to the SQLite database
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve the study plan ID for a given user and theoretical/actual flag.
# Args:
#    - user_id (int): Identifier for the user.
#    - theoretical_flag (int): Flag indicating whether to retrieve theoretical (1) or actual (0) study plan.
# Returns:
#    - int or None: The study plan ID if found, otherwise returns None.
def get_studyPlan_id(user_id, theoretical_flag):

    # Check the theoretical_flag to determine which function to call
    if(theoretical_flag == 0):
        studyPlan = getAcPlan.get_actual_studyplan_by_id(user_id, db_path)
    else:
        studyPlan = getTPlan.get_actual_studyplan_by_id(user_id, db_path)

    # Check if a study plan is found
    if(studyPlan):
        return studyPlan['studyPlan_id']
    else: 
        return None # Return None if no study plan is found