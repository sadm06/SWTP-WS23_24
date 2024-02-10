# test script to get all table names
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_all_tablenames import print_tables

# call function to get all table names
result = print_tables(db_path)

# process results
if isinstance(result, list):
    print("Tabellen in der Datenbank:")
    for table_name in result:
        print(table_name)
else:
    print(result)
