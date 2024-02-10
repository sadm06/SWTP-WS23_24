# test script to get sws value by module code
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_module_sws import get_sws

# sample module code
module_code_to_query = "9000001" #Reflexionsgespräch

# Call the function to retrieve the value of the 'sws' column
sws_value = get_sws(module_code_to_query, db_path)

# check if value if value was found
if sws_value is not None:
    print(f"SWS für das Modul '{module_code_to_query}' beträgt: {sws_value}")
else:
    print(f"Kein Wert gefunden für das Modul '{module_code_to_query}'.")