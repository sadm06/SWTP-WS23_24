import os
import backend.db_interface.get_all_moduleNames_ects as gMN  
import backend.db_interface.get_module_code as getModulCode
import backend.db_interface.get_module_name_by_code as getModulName

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Lists of module codes categorized by semesters and other criteria.
semester_1 = ['CS1013', 'CS1014', 'CS1028', 'MN1007', 'MN1008']
semester_2 = ['CS1016', 'CS1017', 'BA1004', 'MN1009', 'CS1024', 'SK1005']
semester_3 = ['CS1018', 'CS1019', 'CS1020', 'CS1021', 'MN1017']
main = ['CS1022', 'CS1023', 'SK1007','BA1005', 'CS1025', \
        'BI1017', 'CS2345', 'MN1011', 'CS2012', 'IT2001', 'CS2375', 'SK2036', 'SK2013', 'CS2315', 'CS2380', 'II2002', 'SK2022', \
        'CS2384', 'II2019', 'IT2003', 'CS2304', 'CS2339', 'CS2368', 'CS2327', 'CS2022', 'CS2382', 'EB2003', 'BI2025', 'CS2373', \
        'CS2379', 'EB2510', 'II1003', 'II1001', 'SK2020', 'CS2351', 'EB2000', 'CS2353', 'CS2371', 'II2031', 'II2005', 'II2027', \
        'BI2024', 'II1005', 'CS2363', 'CS2362', 'SK2033', 'SK2034', 'SK2035', 'II2021', 'CS2018', 'II2020', 'CS2019', 'CS2377', \
        'II2025', 'CS2333', 'CS2350', 'BI2004', 'BI1016', 'EB2005', 'CS2331', 'SK2017', 'SK2038', 'CS2306', 'CS2364', 'II2004', 'CS2352', \
        'CS2355', 'SK2037', 'CS2378', 'II2028', 'II2030', 'II2018', 'EB2002', 'EB2507', 'II2023', 'II2009', 'CS2370', 'CS2349', \
        'CS2385', 'CS2016', 'II1004', 'SK2032', 'CS2372', 'CS2356', 'SK2007', 'II1002', 'CS2301', 'CS2020', 'CS2383', 'CS2313', \
        'II2008', 'II1006', 'CS2021', 'CS2011', 'CS2023', 'CS2015', 'II2014', 'II2029', 'II2006', 'CS2358', 'CS2361', 'BA2001', \
        'CS2374', 'CS2360', 'CS2320', 'CS2330', 'CS2348', 'CS2334', 'CS2376', 'CS2381', 'II2024', 'BI1012', 'CS2365', 'II2010', \
        'II2026', 'EB2006', 'CS2369', 'CS2335', 'IT2000', '9000001']
last = ['CS3004', 'CS3005', 'CS3006']
internship = ['CS2012', 'CS2022', 'CS2018', 'CS2019', 'CS2016', 'CS2020', 'II1006', 'CS2021', 'CS2011', 'CS2023', 'CS2015']
compulsary = ['CS1013', 'CS1014', 'CS1028', 'MN1007', 'MN1008', 'CS1016', 'CS1017', 'BA1004', 'MN1009', 'CS1024', 'SK1005', \
             'CS1018', 'CS1019', 'CS1020', 'CS1021',  'MN1017', 'CS1022', 'CS1023', 'SK1007','BA1005', 'CS1025']
optional = ['BI1017', 'CS2345', 'MN1011', 'CS2012', 'IT2001', 'CS2375', 'SK2036', 'SK2013', 'CS2315', 'CS2380', 'II2002', 'SK2022', \
        'CS2384', 'II2019', 'IT2003', 'CS2304', 'CS2339', 'CS2368', 'CS2327', 'CS2022', 'CS2382', 'EB2003', 'BI2025', 'CS2373', \
        'CS2379', 'EB2510', 'II1003', 'II1001', 'SK2020', 'CS2351', 'EB2000', 'CS2353', 'CS2371', 'II2031', 'II2005', 'II2027', \
        'BI2024', 'II1005', 'CS2363', 'CS2362', 'SK2033', 'SK2034', 'SK2035', 'II2021', 'CS2018', 'II2020', 'CS2019', 'CS2377', \
        'II2025', 'CS2333', 'CS2350', 'BI2004', 'BI1016', 'EB2005', 'CS2331', 'SK2017', 'SK2038', 'CS2306', 'CS2364', 'CS2352', \
        'CS2355', 'SK2037', 'CS2378', 'II2028', 'II2030', 'II2018', 'EB2002', 'EB2507', 'II2023', 'II2009', 'CS2370', 'CS2349', \
        'CS2385', 'CS2016', 'II1004', 'SK2032', 'CS2372', 'CS2356', 'SK2007', 'II1002', 'CS2301', 'CS2020', 'CS2383', 'CS2313', \
        'II2008', 'II1006', 'CS2021', 'CS2011', 'CS2023', 'CS2015', 'II2014', 'II2029', 'II2006', 'CS2358', 'CS2361', 'BA2001', \
        'CS2374', 'CS2360', 'CS2320', 'CS2330', 'CS2348', 'CS2334', 'CS2376', 'CS2381', 'II2024', 'BI1012', 'CS2365', 'II2010', \
        'II2026', 'EB2006', 'CS2369', 'CS2335', 'IT2000']

# Function to filter and categorize modules based on semester, internship, compulsory, and optional status.
# Output: List of dictionaries containing module information and categorization.
def get_filtered_modules():
    # Retrieve a list of all module names and ECTS from the database.
    module_list = gMN.get_module_info(db_path)

    # Initialize an empty list to store module codes.
    module_codes = []

    # Iterate through each module in the list and get its code.
    for module in module_list:
        module_codes.append(getModulCode.get_module_code_by_name(module[0], db_path))

    # Initialize an empty list to store filtered module information.
    filtered_modules_list = []

    # Iterate through each module code and create a dictionary with categorization information.
    for module_code in module_codes:
        dic = {}

        # Retrieve the module name based on the module code.
        dic['name'] = getModulName.retrieve_module_name([module_code], db_path)

        # Categorize the module based on the semester it belongs to.
        if(module_code in semester_1):
            dic['semester'] = 1
        elif(module_code in semester_2):
            dic['semester'] = 2
        elif(module_code in semester_3):
            dic['semester'] = 3
        elif(module_code in main):
            dic['semester'] = 45
        else:
            dic['semester'] = 0

        # Mark the module as an internship or not.
        if(module_code in internship):
            dic['internship'] = 1
        else:
            dic['internship'] = 0
        
        # Mark the module as compulsory or not.
        if(module_code in compulsary):
            dic['compulsary'] = 1
        else:
            dic['compulsary'] = 0            

        # Mark the module as optional or not.
        if(module_code in optional):
            dic['optional'] = 1
        else:
            dic['optional'] = 0

        # Append the dictionary to the filtered_modules_list.
        filtered_modules_list.append(dic)
        
    return filtered_modules_list