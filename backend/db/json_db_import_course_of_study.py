# imports json data and filters for course of study with replace degree
import requests
import sqlite3

# url for json data
base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"
# setting values for table
university_id = 1
number_modules_value = 30

# function to replace degree
def replace_degree(degree_text):
    # if degree is B.Sc. is return Bachelor of Science
    if 'B.Sc.' in degree_text:
        return 'Bachelor of Science', 180, 1
    # if degree is M.Sc. is return Master of Science
    elif 'M.Sc.' in degree_text:
        return 'Master of Science', 120, 0
    # if degree is M.A. is return Master of Arts
    elif 'M.A.' in degree_text:
        return 'Master of Arts', 120, 0
    else:
        # if degree is not found in list return None
        return 'None', 1, 1
# list of studiengang to import
studiengang_list = [1]

for studiengang in studiengang_list:
    try:
        # get json data from url
        current_url = base_url.format(studiengang=studiengang)
        response = requests.get(current_url)

        # check if status code is 200
        if response.status_code == 200:
            # load json data
            json_data = response.json()
            # loop through json data
            for entry in json_data:
                # check if 'value' and 'text' are in entry
                if 'value' in entry and 'text' in entry:
                    value = entry['value']
                    text = entry['text']
                    # if text is 'Diverse FB MNI Veranstaltungen' or 'FB MNI Klausuren' is delete entry
                    if text in ['Diverse FB MNI Veranstaltungen', 'FB MNI Klausuren']:
                        print(f"Löschen des Eintrags '{text}' aus der Tabelle 'Course_of_study'...")
                        conn = sqlite3.connect('Studytrackr.db')
                        cursor = conn.cursor()
                        # sql query to get all table names
                        delete_query = '''
                            DELETE FROM Course_of_study WHERE name = ?
                        '''
                        cursor.execute(delete_query, (text,))
                        conn.commit()
                        conn.close()
                    # if text is not 'Diverse FB MNI Veranstaltungen' or 'FB MNI Klausuren' is insert entry    
                    else:
                        degree, etc_total, bachelor_flag = replace_degree(text)
                        # connect to database and create cursor
                        conn = sqlite3.connect('Studytrackr.db')
                        cursor = conn.cursor()
                        # sql query to insert values
                        insert_query = '''
                            INSERT INTO Course_of_study (
                                course_of_study_id, university_id, name, degree,
                                etc_total, number_modules, bachelor_flag
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                        '''
                        # execute sql query with data
                        cursor.execute(insert_query, (
                            value, university_id, text, degree,
                            etc_total, number_modules_value, bachelor_flag
                        ))

                        print(f"Eingefügt: ID: {value}, Studiengang: {text}")
                        # commit changes
                        conn.commit()
                        conn.close()
        # error handling if status code is not 200
        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")
    # error handling if sql query fails
    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
