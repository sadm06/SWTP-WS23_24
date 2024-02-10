# test script to print all modules of a professor
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)


from print_all_modules_of_prof import get_module_info_by_prof_surname

# sample data for testing 
prof_surnames = [
    'Bartsch',
    'Beckmann',
    'Bienhaus',
    'Bock',
    'Cemic',
    'Czekansky',
    'Dominik',
    'Dworschak',
    'Franzen',
    'Geisse',
    'Ghobadi',
    'Gogol-Döring',
    'Gundlach',
    'Herzberg',
    'Hohmann',
    'Just',
    'Kammer',
    'Keller',
    'Kneisel',
    'Kreutzer',
    'Magdeburg',
    'Meyer',
    'Müller',
    'Philipp',
    'Priefer',
    'Quibeldey-Cirkel',
    'Recker',
    'Rein',
    'Renz',
    'Ritz',
    'Rudigkeit',
    'Rupp',
    'Schauer',
    'Schmalen',
    'Schneider',
    'Schumann',
    'Siepermann',
    'Süß',
    'Vaupel',
    'von Zabiensky',
    'Wagenknecht',
    'Weigel',
    'Welzel'
]

# Function call to retrieve information on a specific surname
for prof_surname in prof_surnames:
    print(f"Informationen für Professor {prof_surname}:")
    module_info = get_module_info_by_prof_surname(prof_surname, db_path)

    # print the retrieved information for each module with their professor
    for module_name, modules_info in module_info.items():
        print(f"Module Name: {module_name}")
        print("Modules and Professors:")
        for module_code, professor_name in modules_info:
            print(f"Module Code: {module_code}, Professor: {professor_name}")
        print()
