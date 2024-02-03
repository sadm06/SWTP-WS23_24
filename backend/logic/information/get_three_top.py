import os

import backend.logic.information.study_plan_module as studyPlanModule

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve information about the top three modules in a study plan based on grade percentage.
# Input: studyPlan_id - ID of the study plan.
# Output: Dictionary containing information about the top three modules (gold, silver, bronze) including module name and grade point.
def get_top_three_modules(studyPlan_id):
    # Initialize an empty list to store grade percentages.
    grade_list= []
    # Initialize an empty dictionary to store information about the top three modules.
    top_dic = {}

    # Retrieve all modules from the given study plan.
    studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan_id)

     # Determine the number of top modules to consider (3, 2, or 1).
    if(len(studyPlan_module)>=3):
        r = 3
    elif(len(studyPlan_module)==2):
        r = 2
    elif(len(studyPlan_module)==1):
        r = 1

    # Populate the grade_list with grade percentages from the studyPlan_module.
    for module in studyPlan_module:
        grade_list.append(module['grade_percentage'])

    # Enumerate the list to get pairs of (index, value)
    indexed_list = list(enumerate(grade_list))

    # Sort the indices based on the values in descending order
    sorted_indices = sorted(indexed_list, key=lambda x: x[1], reverse=True)

    # Get the top three indices
    top_indices = [index for index, value in sorted_indices[:r]]

    # Populate the top_dic with information about the top three modules.
    if(r==3):
        top_dic['gold_module'] = studyPlan_module[top_indices[0]]['modul_name']
        top_dic['gold_point'] = studyPlan_module[top_indices[0]]['grade_point']
        top_dic['silver_module'] = studyPlan_module[top_indices[1]]['modul_name']
        top_dic['silver_point'] = studyPlan_module[top_indices[1]]['grade_point']
        top_dic['bronze_module'] = studyPlan_module[top_indices[2]]['modul_name']
        top_dic['bronze_point'] = studyPlan_module[top_indices[2]]['grade_point']
    elif(r==2):
        top_dic['gold_module'] = studyPlan_module[top_indices[0]]['modul_name']
        top_dic['gold_point'] = studyPlan_module[top_indices[0]]['grade_point']
        top_dic['silver_module'] = studyPlan_module[top_indices[1]]['modul_name']
        top_dic['silver_point'] = studyPlan_module[top_indices[1]]['grade_point']
        top_dic['bronze_module'] = ''
        top_dic['bronze_point'] = ''
    elif(r==1):
        top_dic['gold_module'] = studyPlan_module[top_indices[0]]['modul_name']
        top_dic['gold_point'] = studyPlan_module[top_indices[0]]['grade_point']
        top_dic['silver_module'] = ''
        top_dic['silver_point'] = ''
        top_dic['bronze_module'] = ''
        top_dic['bronze_point'] = ''

    # Return the top_dic dictionary.
    return top_dic


