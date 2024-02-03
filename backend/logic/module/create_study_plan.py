import os
import backend.db_interface.insert_StudyPlan as sp
import backend.logic.constants as const


# Define the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Create a study plan for a user.
def create_study_plan(user_id, is_theoretical, average_percentage=0, average_point=0.0):
    # Attempt to insert the study plan into the database.
    if(sp.insert_into_studyplan(user_id, is_theoretical,average_percentage,average_point, db_path) == False):
        return const.DB_INSERT_ERROR # Error code if the insertion fails.

    return const.DB_INSERT_SUCCESS # Success code if the insertion is successful.